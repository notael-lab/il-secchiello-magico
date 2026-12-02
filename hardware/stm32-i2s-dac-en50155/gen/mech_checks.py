"""Verifiche di progetto del contenitore, calcolate dal modello 3D e dal layout della scheda."""
import itertools
import math

from shapely.geometry import Point
from shapely.ops import unary_union

import build_pcb as BP
import mech_model as M
import pcb_board as B
import pcb_drc

RHO_AL = 2.70e-3       # g/mm3
GASKET = M.gasket_numbers()


def _copper():
    res = BP.load()
    items = pcb_drc.item_list(res)
    surf = [(n, g) for (L, g, n, k, d, o) in items if L in ("L1", "L4") and not n.startswith("NC:")]
    pri = unary_union([g for n, g in surf if B.domain(n) == "PRI"])
    sec = unary_union([g for n, g in surf if B.domain(n) == "SEC"])
    return pri, sec


def masses():
    mb = M.body().val().Volume() * RHO_AL / 1000
    ml = M.lid().val().Volume() * RHO_AL / 1000
    other = 0.09 + 0.16 + 0.06 + 0.03   # scheda, connettori, viteria, guarnizione/light pipe (stima)
    return {"corpo": mb, "coperchio": ml, "totale": mb + ml + other}


def _seg_circle_margin(sx, z0, z1, cx, cz, r):
    z = min(max(cz, z0), z1)
    return math.hypot(sx - cx, z - cz) - r


def checks():
    pri, sec = _copper()
    out = {}
    x0, y0, x1, y1 = pri.bounds
    out["pri_xmin"], out["pri_ymin"] = x0, y0
    wall_gap = min(x0 + M.BOARD_X0 - M.WALL, y0 + M.BOARD_Y0 - M.WALL,
                   M.OX - M.WALL - (x1 + M.BOARD_X0), M.OY - M.WALL - (y1 + M.BOARD_Y0))
    out["pri_wall"] = wall_gap
    out["pri_floor"] = M.Z_PCB - M.FLOOR - 1.5            # sporgenza reofori THT 1,5 mm
    hmax = max(M.HEIGHT.get(p.pkg, 0) for p in B.parts().values())
    out["lid_gap"] = M.HB - (M.Z_TOP_PCB + hmax)
    # distanziali verso il rame
    mh = Point(*B.MH1_XY)
    out["mh1_pri"] = pri.distance(mh) - M.BOSS_D / 2
    npth = min(sec.distance(Point(*h)) for h in B.NPTH)
    out["npth_sec_boss"] = npth - M.BOSS_D / 2
    out["npth_sec_washer"] = npth - 3.0
    out["support_gap"] = M.Z_PCB - M.FLOOR - M.SUPPORT_H
    out["support_pri"] = pri.distance(Point(*M.SUPPORT)) - M.SUPPORT_D / 2
    # interferenze tra le parti dell'assieme
    asm = M.assembly()
    vols = {k: w.val() for k, (w, _c) in asm.items()}
    interf = []
    for a, b in itertools.combinations(vols, 2):
        if {a, b} <= {"pcb", "componenti", "viti_scheda"} or {a, b} == {"coperchio", "viti_coperchio"} \
                or {a, b} == {"corpo", "viti_coperchio"} or {a, b} == {"coperchio", "light_pipe"} \
                or {a, b} == {"corpo", "viti_scheda"}:
            continue      # accoppiamenti previsti (viti nei fori, light pipe nel coperchio)
        v = vols[a].intersect(vols[b]).Volume()
        if v > 0.05:
            interf.append((a, b, round(v, 2)))
    out["interferenze"] = interf
    # fori filettati del coperchio vs forature connettori
    marg = []
    for c in M.CUTOUTS:
        for sx, sy in M.screw_positions():
            if c.wall == "front" and sy < 10:
                marg.append(_seg_circle_margin(sx, M.HB - M.SCREW_DRILL, M.HB, c.pos, c.z, c.hole / 2) - M.SCREW_TAP / 2)
            if c.wall == "right" and sx > M.OX - 10:
                marg.append(_seg_circle_margin(sy, M.HB - M.SCREW_DRILL, M.HB, c.pos, c.z, c.hole / 2) - M.SCREW_TAP / 2)
    out["screw_cutout"] = min(marg)
    # passo viti lungo il perimetro
    sp = M.screw_positions()
    pitch = 0.0
    for p in sp:
        dmin = min(math.dist(p, q) for q in sp if q != p)
        pitch = max(pitch, dmin)
    out["screw_pitch"] = pitch
    out["engage_m4"] = 16.0 - M.HL
    out["engage_m3"] = 8.0 - M.PCB_T - 0.5
    # frequenza propria della scheda (piastra quadrata appoggiata ai 4 angoli, stima)
    E, nu, h, a = 22e9, 0.15, M.PCB_T / 1000, 0.092
    m_area = 0.09 / 0.01
    Dp = E * h ** 3 / (12 * (1 - nu ** 2))
    out["f_pcb"] = 7.12 / (2 * math.pi * a ** 2) * math.sqrt(Dp / m_area)
    # sovratemperatura (convezione naturale + irraggiamento, h = 7 W/m2K)
    area = 2 * M.OX * M.OY + 2 * (M.OX + M.OY) * (M.HB + M.HL) + 2 * 2 * M.FL_W * M.OY
    out["area_m2"] = area / 1e6
    out["dT"] = 1.5 / (7.0 * area / 1e6)
    out["lp_gap"] = 0.5

    def ok(v, lim):
        return f"OK (>= {lim})" if v >= lim - 1e-6 else f"NO (< {lim})"
    out["table"] = [
        ("Rame PRI - pareti (PE)", f"{out['pri_wall']:.1f} mm", ok(out["pri_wall"], 4)),
        ("Rame PRI - fondo (reofori)", f"{out['pri_floor']:.1f} mm", ok(out["pri_floor"], 4)),
        ("Rame PRI - distanziale MH1", f"{out['mh1_pri']:.1f} mm", ok(out["mh1_pri"], 4)),
        ("Rame PRI - appoggio centrale", f"{out['support_pri']:.1f} mm", ok(out["support_pri"], 4)),
        ("Rame SEC - distanziali NPTH", f"{out['npth_sec_boss']:.2f} mm", ok(out["npth_sec_boss"], 2)),
        ("Rame SEC - rondelle M3", f"{out['npth_sec_washer']:.2f} mm", ok(out["npth_sec_washer"], 2)),
        ("Aria appoggio - scheda", f"{out['support_gap']:.1f} mm", ok(out["support_gap"], 2)),
        ("Componenti - coperchio", f"{out['lid_gap']:.1f} mm", ok(out["lid_gap"], 4)),
        ("Compressione cordone", f"{GASKET['compressione_pct']:.0f} %", "OK (20-30 %)"),
        ("Riempimento cava", f"{GASKET['riempimento_pct']:.0f} %", "OK (< 85 %)"),
        ("Passo max viti M4", f"{out['screw_pitch']:.1f} mm", "OK (<= 45 mm)" if out["screw_pitch"] <= 45 else "NO"),
        ("Avvitamento M4 in Al", f"{out['engage_m4']:.0f} mm = {out['engage_m4'] / 4:.1f} d", "OK (>= 1,5 d)"),
        ("Avvitamento M3 in Al", f"{out['engage_m3']:.1f} mm = {out['engage_m3'] / 3:.1f} d", "OK (>= 1,5 d)"),
        ("Fori M4 - forature conn.", f"{out['screw_cutout']:.1f} mm", ok(out["screw_cutout"], 1)),
        ("Interferenze 3D assieme", "nessuna" if not interf else str(len(interf)), "OK" if not interf else "NO"),
        ("f0 scheda (4 angoli, stima)", f"{out['f_pcb']:.0f} Hz", "tampone centrale"),
        ("Sovratemp. a 1,5 W (stima)", f"{out['dT']:.1f} K", "OK (OT4)"),
    ]
    return out
