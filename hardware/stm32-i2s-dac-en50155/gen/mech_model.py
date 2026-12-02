"""Contenitore IP67 in alluminio per la scheda 100x100 mm: modello 3D parametrico (CadQuery).

Sistema di riferimento del contenitore (E): origine nello spigolo esterno del corpo
(lato X1 / lato flangia sinistra), X verso il lato X2/X3, Y verso il lato posteriore,
Z verso il coperchio. Il piano Z = 0 e' la faccia di appoggio.
Coordinate scheda (B) -> E:  (x + BOARD_X0, y + BOARD_Y0)."""
import math
from dataclasses import dataclass

import cadquery as cq

import pcb_board as B

# ------------------------------------------------------------------ parametri principali
OX, OY = 170.0, 180.0          # corpo, ingombro esterno (senza flange)
WALL = 12.0                    # parete (sede guarnizione + viti fuori dalla tenuta)
FLOOR = 5.0                    # fondo
HB = 46.0                      # altezza corpo
HL = 8.0                       # spessore coperchio
R_OUT = 5.0                    # raggio spigoli verticali esterni
R_CAV = 6.0                    # raggio spigoli cavita' (fresa D12)
CAV = (WALL, WALL, OX - WALL, OY - WALL)

FL_W, FL_T = 20.0, 8.0         # flange di fissaggio (sinistra e destra)
SLOT_L, SLOT_W = 12.0, 6.6     # asole per M6
SLOTS = [(-FL_W / 2, 25.0), (-FL_W / 2, OY - 25.0), (OX + FL_W / 2, 25.0), (OX + FL_W / 2, OY - 25.0)]
EARTH = (-FL_W / 2, OY / 2)    # punto di terra esterno M6 (EN 50153)

BOARD_X0, BOARD_Y0 = 22.0, 37.0
BOSS_H = 10.0                  # distanziali integrati: scheda a Z = FLOOR + BOSS_H
BOSS_D = 7.0
PCB_T = 1.6
Z_PCB = FLOOR + BOSS_H
Z_TOP_PCB = Z_PCB + PCB_T
SUPPORT = (50.0, 60.0)         # appoggio elastico centrale (coordinate scheda)
SUPPORT_D, SUPPORT_H, PAD_T = 12.0, 7.5, 3.0
EARTH_IN = (20.0, 24.0)        # borchia di terra interna M4 (E)
EARTH_IN_D, EARTH_IN_H = 10.0, 5.0

# guarnizione a cordone nella cava del coperchio
CORD_D = 2.5
GROOVE_W, GROOVE_D = 3.4, 1.85
GROOVE_OFF = 9.6               # asse della cava dal bordo esterno
SCREW_OFF = 4.5                # asse viti dal bordo esterno
SCREW_CLR = 4.5                # foro passante nel coperchio
SCREW_TAP, SCREW_THR, SCREW_DRILL = 3.3, 9.0, 11.0

# connettori a pannello (asse a Z_CONN)
Z_CONN = 24.0
SPOT_DEPTH = 6.0               # lamatura interna: parete ridotta a 6 mm in corrispondenza dei connettori


@dataclass
class Cutout:
    ref: str
    wall: str          # "front" (Y=0) o "right" (X=OX)
    pos: float         # X (front) o Y (right)
    z: float
    hole: float        # foro passante
    spot: float        # lamatura interna
    flat: float = 0.0  # piatto antirotazione (distanza dall'asse), 0 = foro tondo
    desc: str = ""


CUTOUTS = [
    Cutout("X1", "front", 40.0, Z_CONN, 16.2, 30.0, 0.0, "M12 A 4 poli maschio, 24 VDC"),
    Cutout("VENT", "front", 140.0, Z_CONN, 12.2, 22.0, 0.0, "valvola di compensazione M12x1,5"),
    Cutout("X2", "right", 66.0 + BOARD_Y0, Z_CONN, 16.2, 30.0, 0.0, "M12 A 5 poli femmina, LINE OUT"),
    Cutout("X3", "right", 106.0 + BOARD_Y0, Z_CONN, 22.5, 32.0, 10.4, "USB 2.0 tipo B IP67 con tappo"),
]

# coperchio: light pipe sopra i LED
LED_REFS = ["D4", "D5", "D10", "D11", "D12", "D13"]
LED_LABEL = {"D4": "24V IN", "D5": "3V3", "D10": "RUN", "D11": "ERR", "D12": "AUDIO", "D13": "USB"}
LED_COLOR = {"D4": "verde", "D5": "verde", "D10": "verde", "D11": "rosso", "D12": "giallo", "D13": "blu"}
LP_HOLE = 3.2                  # foro nel velo del coperchio, light pipe D3
LP_WEB = 2.5                   # spessore residuo del coperchio sopra le tasche
LP_ARRAY = ["D5", "D10", "D11", "D12", "D13"]


def b2e(x, y):
    return x + BOARD_X0, y + BOARD_Y0


def led_xy():
    return {r: b2e(*B.PLACE[r][:2]) for r in LED_REFS}


def screw_positions():
    xs = [SCREW_OFF, 47.25, OX / 2, OX - 47.25, OX - SCREW_OFF]
    ys = [SCREW_OFF, 47.25, OY / 2, OY - 47.25, OY - SCREW_OFF]
    pts = set()
    for x in xs:
        pts.add((x, SCREW_OFF))
        pts.add((x, OY - SCREW_OFF))
    for y in ys:
        pts.add((SCREW_OFF, y))
        pts.add((OX - SCREW_OFF, y))
    return sorted(pts)


def board_holes():
    return [B.MH1_XY] + list(B.NPTH)


def lp_pockets():
    """Tasche dal basso nel coperchio: (cx, cy, lx, ly, viti di serraggio)."""
    L = led_xy()
    xs = [L[r][0] for r in LP_ARRAY]
    y = L[LP_ARRAY[0]][1]
    cx = (min(xs) + max(xs)) / 2
    lx = max(xs) - min(xs) + 18.0
    arr = (cx, y, lx, 14.0, [(cx - lx / 2 - 6, y), (cx + lx / 2 + 6, y)])
    x4, y4 = L["D4"]
    single = (x4, y4, 16.0, 14.0, [(x4 - 14, y4), (x4 + 14, y4)])
    return [arr, single]


# ------------------------------------------------------------------ altezze componenti (stima, mm sopra la scheda)
HEIGHT = {
    "C0603": 0.9, "R0603": 0.5, "FB0603": 0.9, "C0805": 1.25, "R0805": 0.6, "LED0805": 0.8,
    "C1206": 1.6, "R1206": 0.6, "C1210": 2.5, "C1812": 2.0, "R2512": 0.7, "SMA": 2.3, "SMC": 2.4,
    "SOD323": 1.0, "FUSE2410": 1.8, "CAP_SMD_10X10": 10.5, "SOT23-5": 1.2, "SOT23-6": 1.2,
    "TSSOP20": 1.2, "LQFP64": 1.6, "XTAL3225": 0.9, "CMC_SMD_4": 7.0, "CMC_0805_4": 1.2,
    "TP_1.5": 0.1, "TB2_5.08": 11.0, "TB3_3.81": 8.5, "SWD_2X5_1.27": 5.8, "USB_B_THT": 11.0,
    "DIP24_MOD": 10.2, "CAP_DISC_7.5": 14.0, "MH_3.2_PE": 0.0,
}


# ------------------------------------------------------------------ solidi
def _rrect(x0, y0, x1, y1, r, z0, h):
    return (cq.Workplane("XY").workplane(offset=z0).center((x0 + x1) / 2, (y0 + y1) / 2)
            .rect(x1 - x0, y1 - y0).extrude(h).edges("|Z").fillet(r))


def _wall_cyl(c, d, depth_from_outer, length):
    """Cilindro coassiale al foro, che parte a depth_from_outer dentro la parete verso l'interno."""
    if c.wall == "front":
        return (cq.Workplane("XZ", origin=(c.pos, depth_from_outer, c.z)).circle(d / 2)
                .extrude(-length))   # XZ normale = -Y; extrude negativo -> +Y
    return (cq.Workplane("YZ", origin=(OX - depth_from_outer, c.pos, c.z)).circle(d / 2)
            .extrude(-length))


def _wall_hole(c):
    hole = _wall_cyl(c, c.hole, -1.0, WALL + 2.0)
    if c.flat:
        # piatto antirotazione in alto
        if c.wall == "front":
            keep = cq.Workplane("XY").box(60, 60, c.flat + 30, centered=(True, True, False)) \
                .translate((c.pos, 0, c.z - 30))
        else:
            keep = cq.Workplane("XY").box(60, 60, c.flat + 30, centered=(True, True, False)) \
                .translate((OX, c.pos, c.z - 30))
        hole = hole.intersect(keep)
    spot = _wall_cyl(c, c.spot, WALL - SPOT_DEPTH, SPOT_DEPTH + 1.0)
    return hole.union(spot)


def body():
    b = _rrect(0, 0, OX, OY, R_OUT, 0, HB)
    for x0, x1 in ((-FL_W, R_OUT), (OX - R_OUT, OX + FL_W)):
        b = b.union(_rrect(x0, 0, x1, OY, 3.0, 0, FL_T))
    b = b.cut(_rrect(*CAV, R_CAV, FLOOR, HB))
    # distanziali integrati per la scheda
    for (bx, by) in board_holes():
        x, y = b2e(bx, by)
        boss = cq.Workplane("XY").workplane(offset=FLOOR - 0.01).center(x, y).circle(BOSS_D / 2).extrude(BOSS_H + 0.01)
        b = b.union(boss)
        b = b.cut(cq.Workplane("XY").workplane(offset=Z_PCB - 8.0).center(x, y).circle(1.25).extrude(8.0))
    sx, sy = b2e(*SUPPORT)
    b = b.union(cq.Workplane("XY").workplane(offset=FLOOR - 0.01).center(sx, sy)
                .circle(SUPPORT_D / 2).extrude(SUPPORT_H + 0.01))
    ex, ey = EARTH_IN
    b = b.union(cq.Workplane("XY").workplane(offset=FLOOR - 0.01).center(ex, ey)
                .circle(EARTH_IN_D / 2).extrude(EARTH_IN_H + 0.01))
    b = b.cut(cq.Workplane("XY").workplane(offset=FLOOR + EARTH_IN_H - 8.0).center(ex, ey).circle(1.65).extrude(8.0))
    # fori filettati M4 per il coperchio
    for x, y in screw_positions():
        b = b.cut(cq.Workplane("XY").workplane(offset=HB - SCREW_DRILL).center(x, y)
                  .circle(SCREW_TAP / 2).extrude(SCREW_DRILL + 1))
    # flange: asole e punto di terra M6
    for x, y in SLOTS:
        b = b.cut(cq.Workplane("XY").center(x, y).slot2D(SLOT_L, SLOT_W, 0).extrude(FL_T + 1).translate((0, 0, -0.5)))
    b = b.cut(cq.Workplane("XY").center(*EARTH).circle(2.5).extrude(FL_T + 1).translate((0, 0, -0.5)))
    # forature connettori / valvola
    for c in CUTOUTS:
        b = b.cut(_wall_hole(c))
    return b


def lid():
    z0 = HB
    l = _rrect(0, 0, OX, OY, R_OUT, z0, HL)
    l = l.faces(">Z").edges().chamfer(0.8)
    # cava guarnizione (dal basso)
    g0 = GROOVE_OFF - GROOVE_W / 2
    g1 = GROOVE_OFF + GROOVE_W / 2
    r_c = R_CAV + (WALL - GROOVE_OFF)
    outer = _rrect(g0, g0, OX - g0, OY - g0, r_c + GROOVE_W / 2, z0 - 0.01, GROOVE_D + 0.01)
    inner = _rrect(g1, g1, OX - g1, OY - g1, r_c - GROOVE_W / 2, z0 - 0.02, GROOVE_D + 0.03)
    l = l.cut(outer.cut(inner))
    for x, y in screw_positions():
        l = l.cut(cq.Workplane("XY").workplane(offset=z0 - 1).center(x, y).circle(SCREW_CLR / 2).extrude(HL + 2))
    # tasche light pipe, fori nel velo, fori M3 per le piastrine
    for cx, cy, lx, ly, screws in lp_pockets():
        l = l.cut(_rrect(cx - lx / 2, cy - ly / 2, cx + lx / 2, cy + ly / 2, 3.0, z0 - 0.01, HL - LP_WEB + 0.01))
        for sx, sy in screws:
            l = l.cut(cq.Workplane("XY").workplane(offset=z0 - 0.01).center(sx, sy).circle(1.25).extrude(5.0))
    for r, (x, y) in led_xy().items():
        l = l.cut(cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(LP_HOLE / 2).extrude(HL + 1))
    return l


def pcb_assembly():
    """Scheda semplificata: piastra + ingombri componenti (dal piazzamento del layout)."""
    z = Z_PCB
    plate = cq.Workplane("XY").workplane(offset=z).center(BOARD_X0 + 50, BOARD_Y0 + 50).rect(100, 100).extrude(PCB_T)
    for bx, by in board_holes():
        x, y = b2e(bx, by)
        plate = plate.cut(cq.Workplane("XY").workplane(offset=z - 1).center(x, y).circle(1.6).extrude(PCB_T + 2))
    comps = []
    for ref, p in B.parts().items():
        h = HEIGHT.get(p.pkg, 1.0)
        if h <= 0.15:
            continue
        cy = B.courtyard(p)
        x0, y0, x1, y1 = cy.bounds
        sh = 0.25
        x0, y0 = b2e(x0 + sh, y0 + sh)
        x1, y1 = b2e(x1 - sh, y1 - sh)
        comps.append(cq.Workplane("XY").box(x1 - x0, y1 - y0, h, centered=False)
                     .translate((x0, y0, Z_TOP_PCB)).val())
    return plate, cq.Workplane("XY").newObject([cq.Compound.makeCompound(comps)])


def _conn_m12(c, sealing_flange=20.0):
    """Connettore M12 da pannello, semplificato. Esterno: flangia + filetto M12; interno: dado + corpo."""
    parts = []
    IN = WALL - SPOT_DEPTH
    if c.wall == "front":
        def cyl(d, y0, y1):
            return cq.Workplane("XZ", origin=(c.pos, y1, c.z)).circle(d / 2).extrude(y1 - y0)
        parts.append(cq.Workplane("XY").box(sealing_flange, 3.0, sealing_flange).translate((c.pos, -1.5, c.z)))
        parts.append(cyl(12.0, -16.0, -3.0))
        parts.append(cq.Workplane("XY").polygon(6, 22.0 / math.cos(math.pi / 6)).extrude(4.0)
                     .rotate((0, 0, 0), (1, 0, 0), -90).translate((c.pos, IN, c.z)))
        parts.append(cyl(14.0, IN + 4.0, IN + 20.0))
    else:
        def cyl(d, x0, x1):
            return cq.Workplane("YZ", origin=(x0, c.pos, c.z)).circle(d / 2).extrude(x1 - x0)
        parts.append(cq.Workplane("XY").box(3.0, sealing_flange, sealing_flange).translate((OX + 1.5, c.pos, c.z)))
        parts.append(cyl(12.0, OX + 3.0, OX + 16.0))
        parts.append(cq.Workplane("XY").polygon(6, 22.0 / math.cos(math.pi / 6)).extrude(4.0)
                     .rotate((0, 0, 0), (0, 1, 0), -90).translate((OX - IN, c.pos, c.z)))
        parts.append(cyl(14.0, OX - IN - 20.0, OX - IN - 4.0))
    out = parts[0]
    for p in parts[1:]:
        out = out.union(p)
    return out


def _conn_usb(c):
    def cyl(d, x0, x1):
        return cq.Workplane("YZ", origin=(x0, c.pos, c.z)).circle(d / 2).extrude(x1 - x0)
    out = cq.Workplane("XY").box(3.0, 30.0, 30.0).translate((OX + 1.5, c.pos, c.z))
    out = out.union(cyl(26.0, OX + 3.0, OX + 17.0))                     # tappo a vite
    IN = WALL - SPOT_DEPTH
    out = out.union(cyl(30.0, OX - IN - 4.0, OX - IN))                  # ghiera interna
    out = out.union(cq.Workplane("XY").box(16.0, 14.0, 12.0)
                    .translate((OX - IN - 4.0 - 8.0, c.pos, c.z)))      # corpo posteriore USB-B
    return out


def _vent(c):
    out = cq.Workplane("XY").box(16.0, 2.0, 16.0).translate((c.pos, -1.0, c.z))
    out = out.union(cq.Workplane("XZ", origin=(c.pos, -2.0, c.z)).circle(8.0).extrude(6.0))
    out = out.union(cq.Workplane("XZ", origin=(c.pos, WALL - SPOT_DEPTH + 3.0, c.z)).circle(9.0).extrude(3.0))
    return out


def connectors():
    out = {}
    for c in CUTOUTS:
        if c.ref == "X3":
            out[c.ref] = _conn_usb(c)
        elif c.ref == "VENT":
            out[c.ref] = _vent(c)
        else:
            out[c.ref] = _conn_m12(c)
    return out


def light_pipes():
    rods = []
    for r, (x, y) in led_xy().items():
        z0 = Z_TOP_PCB + HEIGHT["LED0805"] + 0.5
        rods.append(cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(1.5)
                    .extrude(HB + HL + 0.3 - z0).val())
    for cx, cy, lx, ly, _s in lp_pockets():
        z = HB + HL - LP_WEB
        # flangia del light pipe + guarnizione piatta + piastrina di serraggio
        rods.append(cq.Workplane("XY").box(lx - 2, ly - 2, 3.0, centered=(True, True, False))
                    .translate((cx, cy, z - 3.0)).val())
        rods.append(cq.Workplane("XY").box(lx + 18, 10.0, 2.0, centered=(True, True, False))
                    .translate((cx, cy, HB - 2.0)).val())
    return cq.Workplane("XY").newObject([cq.Compound.makeCompound(rods)])


# ------------------------------------------------------------------ grandezze derivate
def groove_length():
    r_c = R_CAV + (WALL - GROOVE_OFF)
    lx = OX - 2 * GROOVE_OFF
    ly = OY - 2 * GROOVE_OFF
    return 2 * (lx + ly) - 8 * r_c + 2 * math.pi * r_c


def gasket_numbers():
    area = math.pi * CORD_D ** 2 / 4
    return {"compressione_pct": 100 * (CORD_D - GROOVE_D) / CORD_D,
            "riempimento_pct": 100 * area / (GROOVE_W * GROOVE_D),
            "lunghezza_mm": groove_length()}


def screws():
    """Viti del coperchio (ISO 7380 M4x16) e della scheda (ISO 14583 M3x8 + rondella)."""
    s = []
    for x, y in screw_positions():
        s.append(cq.Workplane("XY").workplane(offset=HB + HL).center(x, y).circle(3.8).extrude(2.2).val())
        s.append(cq.Workplane("XY").workplane(offset=HB + HL - 16.0).center(x, y).circle(2.0).extrude(16.0).val())
    lid_s = cq.Workplane("XY").newObject([cq.Compound.makeCompound(s)])
    s = []
    for bx, by in board_holes():
        x, y = b2e(bx, by)
        s.append(cq.Workplane("XY").workplane(offset=Z_TOP_PCB).center(x, y).circle(3.0).extrude(0.5).val())
        s.append(cq.Workplane("XY").workplane(offset=Z_TOP_PCB + 0.5).center(x, y).circle(2.8).extrude(2.1).val())
        s.append(cq.Workplane("XY").workplane(offset=Z_TOP_PCB + 0.5 - 8.0).center(x, y).circle(1.5).extrude(8.0).val())
    sx, sy = b2e(*SUPPORT)
    s.append(cq.Workplane("XY").workplane(offset=FLOOR + SUPPORT_H).center(sx, sy)
             .circle(SUPPORT_D / 2).extrude(Z_PCB - FLOOR - SUPPORT_H).val())   # tampone in silicone (compresso)
    return lid_s, cq.Workplane("XY").newObject([cq.Compound.makeCompound(s)])


def assembly(explode=0.0):
    """Dizionario nome -> (Workplane, colore RGB) dell'assieme. explode > 0 solleva coperchio e viti."""
    p, comps = pcb_assembly()
    lid_s, pcb_s = screws()
    out = {
        "corpo": (body(), (0.70, 0.72, 0.76)),
        "coperchio": (lid().translate((0, 0, explode)), (0.78, 0.80, 0.84)),
        "light_pipe": (light_pipes().translate((0, 0, explode)), (0.85, 0.85, 0.55)),
        "viti_coperchio": (lid_s.translate((0, 0, explode * 1.8)), (0.3, 0.3, 0.3)),
        "pcb": (p, (0.1, 0.45, 0.2)),
        "componenti": (comps, (0.25, 0.25, 0.25)),
        "viti_scheda": (pcb_s, (0.3, 0.3, 0.3)),
    }
    for k, w in connectors().items():
        out[k] = (w, (0.15, 0.15, 0.15))
    return out


def export_step(path_dir, base):
    import os
    cq.exporters.export(body(), os.path.join(path_dir, f"{base}_CORPO.step"))
    cq.exporters.export(lid(), os.path.join(path_dir, f"{base}_COPERCHIO.step"))
    asm = cq.Assembly(name="contenitore_IP67")
    for name, (w, col) in assembly().items():
        asm.add(w, name=name, color=cq.Color(*col))
    asm.save(os.path.join(path_dir, f"{base}_ASSIEME.step"))
