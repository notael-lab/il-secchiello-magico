"""Router a griglia (A*, 8 direzioni, 2 layer di segnale L1/L4 + via) con piani interni.

- griglia 0.125 mm; le distanze di isolamento sono applicate dilatando il rame delle altre net
  di (larghezza/2 + clearance) e limitando ogni net alla propria zona di isolamento;
- le net di piano (GND, +3V3, VIN_RTN, VIN_FILT) si collegano ai piani L2/L3 con una via
  accanto a ogni pad SMD; i pad THT toccano direttamente il piano;
- le altre net sono collegate come albero di Steiner (pin piu' vicino all'albero, uno alla volta);
- se qualche net fallisce si ricomincia mettendo prima le net fallite (rip-up globale).
La verifica finale delle distanze viene fatta con geometria esatta (pcb_drc.py)."""
import heapq
import math
from dataclasses import dataclass, field

import numpy as np
from scipy import ndimage
from shapely.geometry import Point, box
from shapely import prepared

import pcb_board as B

RES = 0.125
NX = int(round(B.BOARD_W / RES))
NY = int(round(B.BOARD_H / RES))
TOP, BOT = 0, 1
VIA_COST = 14.0
BOTTOM_PENALTY = 1.15
DIRS = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
        (1, 1, 1.41421), (-1, 1, 1.41421), (1, -1, 1.41421), (-1, -1, 1.41421)]


def c2i(x, y):
    return int(round(x / RES)), int(round(y / RES))


def i2c(i, j):
    return i * RES, j * RES


def disk(r_mm):
    r = r_mm / RES
    n = int(math.ceil(r))
    yy, xx = np.mgrid[-n:n + 1, -n:n + 1]
    return (xx * xx + yy * yy) <= r * r + 1e-9


def raster(geom):
    """Celle il cui centro cade nella geometria."""
    m = np.zeros((NX, NY), bool)
    if geom.is_empty:
        return m
    minx, miny, maxx, maxy = geom.bounds
    i0, j0 = max(0, int(minx / RES) - 1), max(0, int(miny / RES) - 1)
    i1, j1 = min(NX, int(maxx / RES) + 2), min(NY, int(maxy / RES) + 2)
    pg = prepared.prep(geom)
    for i in range(i0, i1):
        x = i * RES
        for j in range(j0, j1):
            if pg.contains(Point(x, j * RES)):
                m[i, j] = True
    return m


def raster_rect(x0, y0, x1, y1):
    m = np.zeros((NX, NY), bool)
    i0, i1 = int(math.ceil(x0 / RES - 1e-9)), int(math.floor(x1 / RES + 1e-9))
    j0, j1 = int(math.ceil(y0 / RES - 1e-9)), int(math.floor(y1 / RES + 1e-9))
    m[max(i0, 0):min(i1, NX - 1) + 1, max(j0, 0):min(j1, NY - 1) + 1] = True
    return m


def raster_circle(x, y, r):
    m = np.zeros((NX, NY), bool)
    ci, cj = x / RES, y / RES
    n = int(r / RES) + 2
    for i in range(max(0, int(ci) - n), min(NX, int(ci) + n + 2)):
        for j in range(max(0, int(cj) - n), min(NY, int(cj) + n + 2)):
            if ((i - ci) ** 2 + (j - cj) ** 2) * RES * RES <= r * r + 1e-9:
                m[i, j] = True
    return m


@dataclass
class Via:
    x: float
    y: float
    net: str
    d: float
    drill: float


@dataclass
class Track:
    pts: list          # [(x,y),...]
    layer: int         # 0 top, 1 bottom
    net: str
    width: float


@dataclass
class Result:
    tracks: list = field(default_factory=list)
    vias: list = field(default_factory=list)
    failed: list = field(default_factory=list)
    plane_links: dict = field(default_factory=dict)   # net -> numero di collegamenti al piano


class Router:
    def __init__(self):
        self.parts = B.parts()
        self.pads = [pd for p in self.parts.values() for pd in B.pads_of(p)]
        self.nets = sorted({pd.net for pd in self.pads if pd.net})
        self.nid = {n: k + 1 for k, n in enumerate(self.nets)}
        self.edge = raster(B.board_outline().buffer(-B.EDGE_CLR))
        hole = np.zeros((NX, NY), bool)
        for h in B.NPTH:
            hole |= raster_circle(h[0], h[1], B.NPTH_KEEPOUT)
        self.nohole = ~hole
        self.zone = {d: raster(g) for d, g in B.ZONES.items()}
        self._mask_cache = {}
        self.pad_core = {}
        for k, pd in enumerate(self.pads):
            if pd.tht and pd.shape == "round":
                m = raster_circle(pd.x, pd.y, pd.w / 2)
            else:
                m = raster_rect(pd.x - pd.w / 2, pd.y - pd.h / 2, pd.x + pd.w / 2, pd.y + pd.h / 2)
            if not m.any():
                m[c2i(pd.x, pd.y)] = True
            self.pad_core[k] = m
        # foratura (per vietare via sopra fori THT) e pad SMD (no via-in-pad)
        self.drill_keep = np.zeros((NX, NY), bool)
        self.smd_area = np.zeros((NX, NY), bool)
        for k, pd in enumerate(self.pads):
            if pd.tht:
                self.drill_keep |= raster_circle(pd.x, pd.y, pd.w / 2 + 0.45)
            else:
                self.smd_area |= self.pad_core[k]

    # -------------------------------------------------------------- maschere
    def allowed_mask(self, dom, w):
        key = (dom, w)
        if key not in self._mask_cache:
            z = self.zone[dom] & self.edge & self.nohole
            shrink = disk(w / 2)
            z = ndimage.binary_erosion(z, structure=shrink, border_value=0)
            self._mask_cache[key] = z
        return self._mask_cache[key]

    # -------------------------------------------------------------- campo di distanza esatto
    # Per ogni layer e cella: d1 = distanza dal rame piu' vicino, n1 = sua net,
    # d2 = distanza dal rame piu' vicino di una net diversa da n1.
    # Distanza dal rame "delle altre net" per la net N: d1 se n1 != N, altrimenti d2.
    RWIN = 1.8   # mm: raggio massimo di interrogazione (> larghezza/2 + clearance di ogni classe)

    def reset_copper(self):
        self.d1 = [np.full((NX, NY), np.inf, np.float32) for _ in (TOP, BOT)]
        self.d2 = [np.full((NX, NY), np.inf, np.float32) for _ in (TOP, BOT)]
        self.n1 = [np.zeros((NX, NY), np.int32) for _ in (TOP, BOT)]
        for k, pd in enumerate(self.pads):
            v = self.nid[pd.net] if pd.net else -(k + 1)
            layers = (TOP, BOT) if pd.tht else (TOP,)
            for L in layers:
                if pd.tht and pd.shape == "round":
                    self._stamp(L, v, pd.x - pd.w / 2, pd.y - pd.w / 2, pd.x + pd.w / 2, pd.y + pd.w / 2,
                                lambda X, Y, pd=pd: np.maximum(np.hypot(X - pd.x, Y - pd.y) - pd.w / 2, 0))
                else:
                    self._stamp(L, v, pd.x - pd.w / 2, pd.y - pd.h / 2, pd.x + pd.w / 2, pd.y + pd.h / 2,
                                lambda X, Y, pd=pd: np.hypot(np.maximum(np.abs(X - pd.x) - pd.w / 2, 0),
                                                             np.maximum(np.abs(Y - pd.y) - pd.h / 2, 0)))

    def _stamp(self, L, v, x0, y0, x1, y1, fdist):
        i0 = max(0, int((x0 - self.RWIN) / RES)); i1 = min(NX, int((x1 + self.RWIN) / RES) + 2)
        j0 = max(0, int((y0 - self.RWIN) / RES)); j1 = min(NY, int((y1 + self.RWIN) / RES) + 2)
        X = (np.arange(i0, i1) * RES)[:, None]
        Y = (np.arange(j0, j1) * RES)[None, :]
        dm = fdist(X, Y).astype(np.float32)
        d1 = self.d1[L][i0:i1, j0:j1]
        d2 = self.d2[L][i0:i1, j0:j1]
        n1 = self.n1[L][i0:i1, j0:j1]
        same = n1 == v
        closer = dm < d1
        nd1 = np.where(same, np.minimum(d1, dm), np.where(closer, dm, d1))
        nd2 = np.where(same, d2, np.where(closer, d1, np.minimum(d2, dm)))
        nn1 = np.where(same, n1, np.where(closer, v, n1))
        self.d1[L][i0:i1, j0:j1] = nd1
        self.d2[L][i0:i1, j0:j1] = nd2
        self.n1[L][i0:i1, j0:j1] = nn1

    def stamp_track(self, pts, layer, net, w):
        v = self.nid[net]
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            def f(X, Y, xa=xa, ya=ya, xb=xb, yb=yb):
                dx, dy = xb - xa, yb - ya
                L2 = dx * dx + dy * dy
                t = np.clip(((X - xa) * dx + (Y - ya) * dy) / L2, 0, 1) if L2 > 0 else 0 * X
                return np.maximum(np.hypot(X - (xa + t * dx), Y - (ya + t * dy)) - w / 2, 0)
            self._stamp(layer, v, min(xa, xb) - w, min(ya, yb) - w, max(xa, xb) + w, max(ya, yb) + w, f)

    def stamp_via(self, x, y, net, d):
        for L in (TOP, BOT):
            self._stamp(L, self.nid[net], x - d, y - d, x + d, y + d,
                        lambda X, Y: np.maximum(np.hypot(X - x, Y - y) - d / 2, 0))

    def dist_other(self, net, L):
        v = self.nid[net]
        return np.where(self.n1[L] != v, self.d1[L], self.d2[L])

    # -------------------------------------------------------------- A*
    def astar(self, free, via_ok, sources, goal_test, goal_xy, max_exp=600000):
        """free: [bytearray top, bytearray bot] indicizzati i*NY+j; sources: lista (L, idx)."""
        gx, gy = (goal_xy[0] / RES, goal_xy[1] / RES) if goal_xy else (None, None)

        def h(idx):
            if gx is None:
                return 0.0
            i, j = divmod(idx, NY)
            dx, dy = abs(i - gx), abs(j - gy)
            return (dx + dy) + (1.41421 - 2) * min(dx, dy)

        g = {}
        came = {}
        pq = []
        for L, idx in sources:
            s = (L, idx, 8)
            g[s] = 0.0
            came[s] = None
            heapq.heappush(pq, (h(idx), 0.0, s))
        exp = 0
        while pq:
            f, gc, s = heapq.heappop(pq)
            if gc > g.get(s, 1e18) + 1e-9:
                continue
            L, idx, d = s
            if goal_test(L, idx):
                path = []
                while s is not None:
                    path.append(s)
                    s = came[s]
                return path[::-1]
            exp += 1
            if exp > max_exp:
                return None
            i, j = divmod(idx, NY)
            fl = free[L]
            mult = BOTTOM_PENALTY if L == BOT else 1.0
            for k, (di, dj, c) in enumerate(DIRS):
                ni, nj = i + di, j + dj
                if ni < 0 or nj < 0 or ni >= NX or nj >= NY:
                    continue
                nidx = ni * NY + nj
                if not fl[nidx]:
                    continue
                if di and dj and not (fl[i * NY + nj] or fl[ni * NY + j]):
                    continue
                turn = 0.0 if d in (8, k) else (0.3 if _angle(d, k) <= 45 else 1.2)
                ns = (L, nidx, k)
                ng = gc + c * mult + turn
                if ng < g.get(ns, 1e18) - 1e-9:
                    g[ns] = ng
                    came[ns] = s
                    heapq.heappush(pq, (ng + h(nidx), ng, ns))
            if via_ok[idx]:
                ns = (1 - L, idx, 8)
                if free[1 - L][idx]:
                    ng = gc + VIA_COST
                    if ng < g.get(ns, 1e18) - 1e-9:
                        g[ns] = ng
                        came[ns] = s
                        heapq.heappush(pq, (ng + h(idx), ng, ns))
        return None

    # -------------------------------------------------------------- routing di una net
    MARGIN = 0.02

    def prepare(self, net, width=None):
        nc = B.netclass(net)
        if width is not None:
            nc = B.NetClass(nc.name, width, nc.clearance, nc.via_d, nc.via_drill)
        dom = B.domain(net)
        allow = self.allowed_mask(dom, nc.width)
        do = [self.dist_other(net, L) for L in (TOP, BOT)]
        r_t = nc.width / 2 + nc.clearance + self.MARGIN
        fm = [allow & (do[L] >= r_t) for L in (TOP, BOT)]
        for k, pd in enumerate(self.pads):
            if pd.net == net:
                for L in ((TOP, BOT) if pd.tht else (TOP,)):
                    ok = self.pad_core[k] & (do[L] >= r_t)
                    if not ok.any():
                        ok = np.zeros((NX, NY), bool)
                        ok[c2i(pd.x, pd.y)] = True
                    fm[L] |= ok
        free = [bytearray(m.ravel().astype(np.uint8).tobytes()) for m in fm]
        r_v = nc.via_d / 2 + nc.clearance + self.MARGIN
        vallow = self.allowed_mask(dom, nc.via_d)
        no_pad = ndimage.binary_dilation(self.smd_area, structure=disk(nc.via_d / 2 + 0.1)) | \
            ndimage.binary_dilation(self.drill_keep, structure=disk(nc.via_d / 2))
        via = vallow & (do[TOP] >= r_v) & (do[BOT] >= r_v) & ~no_pad
        return nc, free, bytearray(via.ravel().astype(np.uint8).tobytes())

    def path_to_geo(self, path, net, nc, res):
        """Converte la sequenza di stati in tracce e via."""
        segs, vias = [], []
        cur_layer, cur = path[0][0], [path[0][1]]
        for (L, idx, _d) in path[1:]:
            if L != cur_layer:
                vias.append(idx)
                segs.append((cur_layer, cur))
                cur_layer, cur = L, [idx]
            else:
                cur.append(idx)
        segs.append((cur_layer, cur))
        out_tracks = []
        for L, cells in segs:
            pts = [i2c(*divmod(c, NY)) for c in cells]
            pts = _simplify(pts)
            if len(pts) >= 2:
                out_tracks.append(Track(pts, L, net, nc.width))
        out_vias = [Via(*i2c(*divmod(c, NY)), net, nc.via_d, nc.via_drill) for c in vias]
        return out_tracks, out_vias

    def commit(self, tracks, vias, res):
        for t in tracks:
            self.stamp_track(t.pts, t.layer, t.net, t.width)
            res.tracks.append(t)
        for v in vias:
            self.stamp_via(v.x, v.y, v.net, v.d)
            res.vias.append(v)

    def pad_sources(self, k):
        pd = self.pads[k]
        idxs = np.flatnonzero(self.pad_core[k].ravel())
        layers = (TOP, BOT) if pd.tht else (TOP,)
        return [(L, int(i)) for L in layers for i in idxs]

    def route_plane_net(self, net, res):
        stub_w = 0.25 if B.domain(net) == "SEC" else None
        nc, free, via_ok = self.prepare(net, stub_w)
        links = 0
        ok = True
        for k, pd in enumerate(self.pads):
            if pd.net != net:
                continue
            if pd.tht:
                links += 1
                continue
            src = self.pad_sources(k)
            # la via deve stare sul layer top, in posizione ammessa
            path = self.astar(free, via_ok, src, lambda L, idx: L == TOP and via_ok[idx],
                              None, max_exp=60000)
            if path is None:
                ok = False
                res.failed.append(f"{net}:{pd.part}.{pd.pad}")
                continue
            last = path[-1][1]
            x, y = i2c(*divmod(last, NY))
            tracks = []
            if len(path) > 1:
                pts = _simplify([(pd.x, pd.y)] + [i2c(*divmod(s[1], NY)) for s in path])
                tracks = [Track(pts, TOP, net, nc.width)]
            vias = [Via(x, y, net, nc.via_d, nc.via_drill)]
            self.commit(tracks, vias, res)
            links += 1
            # aggiorna gli ostacoli locali: il rame appena posato e' della stessa net, nessun blocco
            nc, free, via_ok = self.prepare(net, stub_w)
        res.plane_links[net] = links
        return ok

    def route_signal_net(self, net, res):
        nc, free, via_ok = self.prepare(net)
        ks = [k for k, pd in enumerate(self.pads) if pd.net == net]
        if len(ks) < 2:
            return True
        # ordine: dal pad piu' a sinistra-in basso, poi il piu' vicino all'albero
        connected = [ks[0]]
        todo = ks[1:]
        tree = set(self.pad_sources(ks[0]))
        ok = True
        while todo:
            def dist(k):
                p = self.pads[k]
                return min(math.hypot(p.x - self.pads[c].x, p.y - self.pads[c].y) for c in connected)
            todo.sort(key=dist)
            k = todo.pop(0)
            target = set(self.pad_sources(k))
            pd = self.pads[k]
            path = self.astar(free, via_ok, list(tree), lambda L, idx: (L, idx) in target,
                              (pd.x, pd.y))
            if path is None:
                ok = False
                res.failed.append(f"{net}:{pd.part}.{pd.pad}")
                continue
            tracks, vias = self.path_to_geo(path, net, nc, res)
            # prolunga la traccia fino al centro del pad di destinazione/partenza
            _extend_to_pads(tracks, self.pads, ks, net)
            self.commit(tracks, vias, res)
            connected.append(k)
            for s in path:
                tree.add((s[0], s[1]))
            tree |= target
            for v in vias:
                ci = c2i(v.x, v.y)
                tree.add((TOP, ci[0] * NY + ci[1]))
                tree.add((BOT, ci[0] * NY + ci[1]))
        return ok

    # -------------------------------------------------------------- tutto
    def run(self, order_hint=None, verbose=True):
        self.reset_copper()
        res = Result()
        plane = [n for n in self.nets if n in B.PLANE_NETS]
        sig = [n for n in self.nets if n not in B.PLANE_NETS]

        def hpwl(n):
            xs = [p.x for p in self.pads if p.net == n]
            ys = [p.y for p in self.pads if p.net == n]
            return (max(xs) - min(xs)) + (max(ys) - min(ys))
        sig.sort(key=lambda n: (0 if B.netclass(n).width > 0.3 else 1, hpwl(n)))
        if order_hint:
            sig = [n for n in order_hint if n in sig] + [n for n in sig if n not in order_hint]
        for n in plane:
            self.route_plane_net(n, res)
        for n in sig:
            ok = self.route_signal_net(n, res)
            if verbose:
                print(f"  {n:14s} {'ok' if ok else 'FALLITA'}", flush=True)
        return res


def route_all(max_pass=5, verbose=True):
    """Ripete il routing mettendo in testa le net fallite finche' tutto e' collegato."""
    best = None
    hint = []
    for k in range(max_pass):
        r = Router()
        res = r.run(order_hint=hint, verbose=False)
        failed_nets = []
        for f in res.failed:
            n = f.split(":")[0]
            if n not in failed_nets:
                failed_nets.append(n)
        if verbose:
            print(f"passaggio {k + 1}: {len(res.failed)} connessioni mancanti {res.failed}", flush=True)
        if best is None or len(res.failed) < len(best[0].failed):
            best = (res, r)
        if not res.failed:
            break
        hint = failed_nets + [n for n in hint if n not in failed_nets]
    return best


def _angle(d1, d2):
    a = DIRS[d1]
    b = DIRS[d2]
    a1 = math.degrees(math.atan2(a[1], a[0]))
    a2 = math.degrees(math.atan2(b[1], b[0]))
    x = abs(a1 - a2) % 360
    return min(x, 360 - x)


def _simplify(pts):
    if len(pts) <= 2:
        return pts
    out = [pts[0]]
    for k in range(1, len(pts) - 1):
        x0, y0 = out[-1]
        x1, y1 = pts[k]
        x2, y2 = pts[k + 1]
        if abs((x1 - x0) * (y2 - y1) - (y1 - y0) * (x2 - x1)) < 1e-9:
            continue
        out.append(pts[k])
    out.append(pts[-1])
    return out


def _extend_to_pads(tracks, pads, ks, net):
    for t in tracks:
        for end in (0, -1):
            x, y = t.pts[end]
            for k in ks:
                p = pads[k]
                if (t.layer == TOP or p.tht) and abs(x - p.x) <= p.w / 2 + 1e-6 and abs(y - p.y) <= p.h / 2 + 1e-6:
                    if (p.x, p.y) != (x, y):
                        if end == 0:
                            t.pts.insert(0, (p.x, p.y))
                        else:
                            t.pts.append((p.x, p.y))
                    break
