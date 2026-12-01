"""Geometria esatta del PCB (shapely): piani interni, DRC di isolamento e di connettivita'."""
from collections import defaultdict

from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union
from shapely.strtree import STRtree

import pcb_board as B

LAYERS = ["L1", "L2", "L3", "L4"]
PLANE_CLR_SEC = 0.30
PLANE_CLR_PRI = 0.60


def item_list(res):
    """Elementi di rame: (layer, geom, net, tipo, descrizione, id oggetto fisico)."""
    items = []
    for p in B.parts().values():
        for pd in B.pads_of(p):
            net = pd.net or f"NC:{pd.part}.{pd.pad}"
            g = pd.poly()
            desc = f"pad {pd.part}.{pd.pad}"
            if pd.tht:
                for L in LAYERS:
                    if L in ("L1", "L4"):
                        items.append((L, g, net, "pad", desc, ("P", pd.part, pd.pad)))
                    else:
                        items.append((L, Point(pd.x, pd.y).buffer(pd.drill / 2 + 0.25, 24), net, "barrel",
                                      desc, ("P", pd.part, pd.pad)))
            else:
                items.append(("L1", g, net, "pad", desc, ("P", pd.part, pd.pad)))
    for t in res.tracks:
        L = "L1" if t.layer == 0 else "L4"
        for a, b in zip(t.pts, t.pts[1:]):
            items.append((L, LineString([a, b]).buffer(t.width / 2, 12), t.net, "track", f"traccia {t.net}", None))
    for vk, v in enumerate(res.vias):
        for L in LAYERS:
            r = v.d / 2   # via con pad 0.6 mm uguale su tutti i layer
            items.append((L, Point(v.x, v.y).buffer(r, 16), v.net, "via", f"via {v.net}", ("V", vk)))
    return items


def clearance_of(net):
    if net.startswith("NC:"):
        return B.NC_SIG.clearance
    return B.netclass(net).clearance


def planes(res):
    """Ritorna {layer: [(net, poligono)]} per L2 e L3."""
    out = {"L2": [], "L3": []}
    board = B.board_outline().buffer(-B.EDGE_CLR)
    holes = unary_union([Point(h).buffer(B.NPTH_KEEPOUT, 32) for h in B.NPTH])
    pads = [pd for p in B.parts().values() for pd in B.pads_of(p)]
    for net, li in B.PLANE_NETS.items():
        L = "L2" if li == 1 else "L3"
        dom = B.domain(net)
        clr = PLANE_CLR_PRI if dom == "PRI" else PLANE_CLR_SEC
        region = B.ZONES[dom].intersection(board).difference(holes)
        anti = []
        for v in res.vias:
            if v.net != net:
                anti.append(Point(v.x, v.y).buffer(v.drill / 2 + 0.25 + clr, 16))
        for pd in pads:
            if pd.tht and pd.net != net:
                anti.append(Point(pd.x, pd.y).buffer(pd.w / 2 + clr, 24))
        poly = region.difference(unary_union(anti)) if anti else region
        # elimina le isole di rame non collegate (nessuna via/pad della net)
        anchors = [Point(v.x, v.y) for v in res.vias if v.net == net] + \
                  [Point(pd.x, pd.y) for pd in pads if pd.tht and pd.net == net]
        geoms = list(getattr(poly, "geoms", [poly]))
        keep = [g for g in geoms if any(g.intersects(a) for a in anchors)]
        if keep:
            out[L].append((net, unary_union(keep)))
    return out


def drc(res):
    report = {"clearance": [], "domain": [], "unconnected": [], "edge": [], "islands": []}
    items = item_list(res)
    pl = planes(res)
    for L, lst in pl.items():
        for net, g in lst:
            items.append((L, g, net, "plane", f"piano {net}", None))
    # ---- distanze tra net diverse sullo stesso layer
    for L in LAYERS:
        lst = [it for it in items if it[0] == L]
        geoms = [it[1] for it in lst]
        tree = STRtree(geoms)
        for a, it in enumerate(lst):
            ca = clearance_of(it[2])
            for b in tree.query(it[1].buffer(0.7)):
                if b <= a:
                    continue
                jt = lst[b]
                if jt[2] == it[2]:
                    continue
                need = max(ca, clearance_of(jt[2]))
                if "plane" in (it[3], jt[3]):
                    need = max(need, PLANE_CLR_SEC)
                if it[3] in ("pad",) and jt[3] in ("pad",) and it[4].split(".")[0] == jt[4].split(".")[0]:
                    need = min(need, 0.15)      # pad dello stesso componente: geometria del costruttore
                dist = it[1].distance(jt[1])
                if dist < need - 0.01:
                    report["clearance"].append((L, round(dist, 3), need, it[4], jt[4]))
    # ---- bordo scheda e fori
    edge = B.board_outline().exterior
    for L, g, net, kind, desc, _o in items:
        if kind in ("track", "via") and g.distance(edge) < B.EDGE_CLR - 0.01:
            report["edge"].append((L, desc))
        if kind in ("track", "via", "plane"):
            for h in B.NPTH:
                if g.distance(Point(h)) < B.NPTH_KEEPOUT - 0.01:
                    report["edge"].append((L, desc + f" vicino al foro {h}"))
    # ---- isolamento tra domini (tutti i layer insieme, ponti esclusi dalla propria parte)
    by_dom = defaultdict(list)
    bridge_items = []
    for L, g, net, kind, desc, _o in items:
        if net.startswith("NC:"):
            continue
        part = desc.split()[1].split(".")[0] if kind in ("pad", "barrel") else None
        if part in B.BRIDGES:
            bridge_items.append((part, B.domain(net), g, desc))
        else:
            by_dom[B.domain(net)].append(g)
    U = {d: unary_union(v) for d, v in by_dom.items()}
    gaps = {}
    for (a, b), need in B.GAPS.items():
        dist = U[a].distance(U[b])
        gaps[(a, b)] = dist
        if dist < need - 0.01:
            report["domain"].append(f"{a}-{b}: {dist:.2f} mm < {need} mm")
    for part, dom, g, desc in bridge_items:
        for (a, b), need in B.GAPS.items():
            if dom not in (a, b):
                continue
            other = b if dom == a else a
            # rame dell'altro dominio, esclusi i pad dello stesso componente ponte
            others = [g2 for (p2, d2, g2, _) in bridge_items if d2 == other and p2 != part] + [U[other]]
            dist = unary_union(others).distance(g)
            if dist < need - 0.01:
                report["domain"].append(f"{desc} ({dom}) - {other}: {dist:.2f} mm < {need} mm")
            gaps[(a, b)] = min(gaps[(a, b)], dist)
    # ---- connettivita'
    by_net = defaultdict(list)
    for it in items:
        if not it[2].startswith("NC:"):
            by_net[it[2]].append(it)
    for net, lst in by_net.items():
        parent = list(range(len(lst)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        geoms = [it[1].buffer(0.005) for it in lst]
        for L in LAYERS:
            idx = [k for k, it in enumerate(lst) if it[0] == L]
            if not idx:
                continue
            tree = STRtree([geoms[k] for k in idx])
            for a, k in enumerate(idx):
                for b in tree.query(geoms[k]):
                    m = idx[b]
                    if m != k and geoms[k].intersects(geoms[m]):
                        parent[find(k)] = find(m)
        # stesso pad/via su layer diversi = stesso oggetto
        same = defaultdict(list)
        for k, it in enumerate(lst):
            if it[5] is not None:
                same[it[5]].append(k)
        for ks in same.values():
            for k in ks[1:]:
                parent[find(k)] = find(ks[0])
        pads_roots = {find(k) for k, it in enumerate(lst) if it[3] == "pad"}
        if len(pads_roots) > 1:
            report["unconnected"].append((net, len(pads_roots)))
    report["gaps"] = gaps
    return report, pl


def stats(res):
    length = defaultdict(float)
    for t in res.tracks:
        for a, b in zip(t.pts, t.pts[1:]):
            length["L1" if t.layer == 0 else "L4"] += LineString([a, b]).length
    return {"tracce_mm": dict(length), "via": len(res.vias),
            "componenti": len(B.parts()),
            "pad": sum(len(B.pads_of(p)) for p in B.parts().values())}
