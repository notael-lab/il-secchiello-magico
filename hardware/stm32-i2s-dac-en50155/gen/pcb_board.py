"""Definizione della scheda: contorno 100x100 mm, stackup 4 layer, zone di isolamento
EN 50124-1, piazzamento dei componenti e regole di progetto."""
from dataclasses import dataclass
from shapely.geometry import box, Point, Polygon
from shapely.ops import unary_union

import design as D
from model import rot_xy

BOARD_W, BOARD_H = 100.0, 100.0
EDGE_CLR = 0.5          # rame - bordo scheda

# ------------------------------------------------------------------ stackup
STACKUP = [
    ("L1", "Top",    "Segnali + componenti SMD", "Cu 35 um + finitura ENIG"),
    ("",   "Prepreg", "", "0.2 mm"),
    ("L2", "GND",    "Piano di massa: GND (secondario) / VIN_RTN (primario)", "Cu 35 um"),
    ("",   "Core",   "", "1.0 mm FR4 Tg 170, CTI >= 600 (gruppo I)"),
    ("L3", "PWR",    "Piano alimentazione: +3V3 (secondario) / VIN_FILT (primario)", "Cu 35 um"),
    ("",   "Prepreg", "", "0.2 mm"),
    ("L4", "Bottom", "Segnali", "Cu 35 um + finitura ENIG"),
]
THICKNESS = "1.6 mm"

# ------------------------------------------------------------------ zone di isolamento
# Domini elettrici: PRI = batteria veicolo (non isolato), SEC = logica isolata, PE = cassa.
PRI_NETS = {"VIN_P_RAW", "VIN_F", "VIN_N", "VIN_RP", "VIN_FILT", "VIN_RTN", "LED_VIN_A"}
PE_NETS = {"PE"}


def domain(net):
    if net in PRI_NETS:
        return "PRI"
    if net in PE_NETS:
        return "PE"
    return "SEC"


MH1_XY = (4.0, 4.0)
ZONES = {
    "PRI": box(12.0, 0.0, 52.0, 44.0),
    "PE": unary_union([box(0.0, 0.0, 6.5, 57.0), Point(*MH1_XY).buffer(3.3)]),
    "SEC": unary_union([box(10.0, 49.0, BOARD_W, BOARD_H), box(57.0, 0.0, BOARD_W, BOARD_H),
                        box(0.0, 59.5, BOARD_W, BOARD_H)]),
}
# distanze minime in aria e superficiali richieste tra domini (vedi nota EN 50124-1)
GAPS = {("PRI", "SEC"): 5.0, ("PE", "PRI"): 4.0, ("PE", "SEC"): 2.0}
BRIDGES = {"U1", "C1", "C2", "C9", "R1"}   # componenti che attraversano la barriera

NPTH = [(96.0, 4.0), (4.0, 96.0), (96.0, 96.0)]   # fori M3 non metallizzati
NPTH_DRILL = 3.2
NPTH_KEEPOUT = 5.0                                # raggio senza rame (testa vite + 2 mm)

# ------------------------------------------------------------------ regole
@dataclass
class NetClass:
    name: str
    width: float
    clearance: float
    via_d: float
    via_drill: float


NC_SIG = NetClass("Segnale", 0.25, 0.20, 0.6, 0.3)
NC_PWR = NetClass("Potenza", 0.40, 0.20, 0.6, 0.3)
NC_PRI = NetClass("Primario", 1.00, 0.50, 0.9, 0.45)
NC_PE = NetClass("PE", 1.00, 0.50, 0.9, 0.45)
PWR_NETS = {"+5V", "+5V_A", "+3V3A", "USB_VBUS", "+3V3"}
PLANE_NETS = {"GND": 1, "+3V3": 2, "VIN_RTN": 1, "VIN_FILT": 2}   # net -> indice layer interno


def netclass(net):
    if net in PRI_NETS:
        return NC_PRI
    if net in PE_NETS:
        return NC_PE
    if net in PWR_NETS:
        return NC_PWR
    return NC_SIG


# ------------------------------------------------------------------ courtyard per package
COURT = {
    "C0603": (-1.55, -0.8, 1.55, 0.8), "R0603": (-1.55, -0.8, 1.55, 0.8),
    "FB0603": (-1.55, -0.8, 1.55, 0.8),
    "C0805": (-1.7, -0.95, 1.7, 0.95), "R0805": (-1.7, -0.95, 1.7, 0.95),
    "LED0805": (-1.7, -0.95, 1.7, 0.95),
    "C1206": (-2.15, -1.1, 2.15, 1.1), "R1206": (-2.15, -1.1, 2.15, 1.1),
    "C1210": (-2.15, -1.55, 2.15, 1.55), "C1812": (-2.8, -1.9, 2.8, 1.9),
    "R2512": (-3.9, -1.9, 3.9, 1.9),
    "SMA": (-3.4, -1.5, 3.4, 1.5), "SMC": (-4.9, -3.2, 4.9, 3.2), "SOD323": (-1.7, -0.8, 1.7, 0.8),
    "FUSE2410": (-3.7, -1.6, 3.7, 1.6), "CAP_SMD_10X10": (-6.2, -5.4, 6.2, 5.4),
    "SOT23-5": (-1.8, -1.9, 1.8, 1.9), "SOT23-6": (-1.8, -1.9, 1.8, 1.9),
    "TSSOP20": (-3.8, -3.5, 3.8, 3.5), "LQFP64": (-6.6, -6.6, 6.6, 6.6),
    "XTAL3225": (-1.9, -1.6, 1.9, 1.6), "CMC_SMD_4": (-5.5, -4.6, 5.5, 4.6),
    "CMC_0805_4": (-1.3, -1.0, 1.3, 1.0), "TP_1.5": (-1.0, -1.0, 1.0, 1.0),
    "TB2_5.08": (-3.05, -4.5, 8.13, 4.5), "TB3_3.81": (-2.4, -4.0, 10.02, 4.0),
    "SWD_2X5_1.27": (-3.4, -3.4, 3.4, 3.4), "USB_B_THT": (-6.5, -3.5, 6.5, 14.0),
    "DIP24_MOD": (-16.2, -10.4, 16.2, 10.4), "CAP_DISC_7.5": (-5.0, -2.8, 5.0, 2.8),
    "MH_3.2_PE": (-3.5, -3.5, 3.5, 3.5),
}

# ------------------------------------------------------------------ piazzamento (x, y, rot)
PLACE = {
    # ---- primario
    "J1": (16.0, 5.0, 0), "F1": (16.0, 14.0, 90), "D1": (16.0, 23.5, 270),
    "D2": (25.0, 15.0, 90), "C3": (23.5, 24.5, 0), "L1": (22.5, 35.0, 0),
    "C4": (31.0, 34.0, 90), "C5": (35.0, 21.0, 90), "C6": (35.0, 7.5, 90),
    "R2": (45.0, 35.5, 90), "D4": (45.0, 40.0, 270), "TP5": (33.5, 41.5, 0), "TP6": (38.5, 41.5, 0),
    "U1": (58.0, 20.0, 0),
    # ---- ponti verso PE
    "MH1": (MH1_XY[0], MH1_XY[1], 0), "C1": (8.0, 16.0, 180), "C2": (8.0, 28.0, 180),
    "C9": (8.0, 56.0, 180), "R1": (8.0, 51.2, 180),
    # ---- alimentazione secondaria
    "C7": (67.0, 34.0, 0), "D3": (67.0, 38.5, 180),
    "C10": (79.0, 38.0, 90), "U2": (84.0, 38.0, 0), "C11": (89.5, 38.0, 90),
    "FB1": (79.0, 31.0, 0), "C12": (79.0, 26.0, 90), "U3": (84.0, 26.0, 0), "C13": (89.5, 26.0, 90),
    "TP1": (78.0, 45.0, 0), "TP2": (82.0, 45.0, 0), "TP3": (86.0, 45.0, 0), "TP4": (90.0, 45.0, 0),
    # ---- MCU
    "U4": (52.0, 74.0, 0),
    "Y1": (39.5, 76.5, 90), "C29": (36.5, 79.5, 0), "C30": (36.5, 73.5, 0),
    "C20": (49.0, 64.5, 90), "C21": (57.5, 64.5, 90), "C22": (62.0, 78.0, 90), "C23": (47.5, 84.0, 90),
    "C24": (44.0, 64.5, 90), "C25": (43.0, 81.5, 90),
    "FB2": (37.0, 67.0, 0), "C26": (41.5, 68.5, 90), "C27": (43.5, 71.0, 90),
    "C28": (43.0, 75.0, 90), "R10": (51.5, 84.0, 90), "R11": (54.0, 63.0, 90),
    "R4": (72.0, 44.0, 90), "R5": (72.0, 39.5, 90), "C14": (74.5, 39.5, 90),
    "J2": (64.0, 93.0, 0),
    # ---- LED (bordo superiore)
    "D5": (14.0, 95.0, 270), "D10": (20.0, 95.0, 270), "D11": (26.0, 95.0, 270),
    "D12": (32.0, 95.0, 270), "D13": (38.0, 95.0, 270),
    "R3": (14.0, 89.5, 270), "R12": (20.0, 89.5, 270), "R13": (26.0, 89.5, 270),
    "R14": (32.0, 89.5, 270), "R15": (38.0, 89.5, 270),
    # ---- DAC
    "U5": (77.0, 66.0, 180),
    "R30": (65.0, 73.5, 0), "R31": (65.0, 71.5, 0), "R32": (65.0, 69.5, 0), "R33": (65.0, 67.5, 0),
    "R34": (69.0, 60.0, 90), "R35": (66.0, 60.0, 90),
    "C31": (72.0, 73.5, 0), "C32": (72.0, 76.0, 0), "C33": (82.5, 73.5, 0), "C34": (82.5, 76.0, 0),
    "C35": (72.5, 59.5, 90), "C36": (75.0, 59.0, 90),
    "C37": (82.0, 59.5, 90), "C38": (84.5, 59.5, 90), "C39": (79.0, 59.5, 90),
    "R36": (84.5, 63.5, 0), "R37": (84.5, 69.5, 0), "C40": (87.5, 61.0, 90), "C41": (87.5, 72.0, 90),
    "D30": (90.0, 61.0, 90), "D31": (90.0, 72.0, 90),
    "J3": (96.5, 62.5, 90),
    # ---- USB
    "J4": (84.0, 86.5, 0), "U6": (75.5, 86.0, 0), "L2": (70.5, 84.0, 0),
    "R40": (66.0, 82.5, 0), "R41": (66.0, 80.5, 0), "R42": (61.0, 83.5, 90),
    "R43": (74.0, 92.0, 90), "R44": (74.0, 96.5, 90), "C42": (71.5, 96.5, 90), "C43": (71.5, 92.0, 90),
    "R45": (93.5, 81.5, 90), "C44": (97.0, 81.5, 90),
}


# ------------------------------------------------------------------ geometria
@dataclass
class PadGeo:
    part: str
    pad: str
    pin: str
    net: str
    x: float
    y: float
    w: float
    h: float
    tht: bool
    drill: float = 0.0
    shape: str = "rect"     # rect / round / square

    def poly(self, grow=0.0):
        if self.tht and self.shape == "round":
            return Point(self.x, self.y).buffer(self.w / 2 + grow, 32)
        return box(self.x - self.w / 2 - grow, self.y - self.h / 2 - grow,
                   self.x + self.w / 2 + grow, self.y + self.h / 2 + grow)


def parts():
    return {p.ref: p for p in D.all_parts()}


def pads_of(part):
    x0, y0, rot = PLACE[part.ref]
    pk = D.PACKAGES[part.pkg]
    pad2pin = {pin.pad: pin.name for pin in part.sym.pins}
    out = []
    for n, x, y, dx, dy, rnd in pk.smds:
        px, py = rot_xy(x, y, rot)
        w, h = (dx, dy) if rot in (0, 180) else (dy, dx)
        pin = pad2pin.get(n)
        out.append(PadGeo(part.ref, n, pin, part.nets.get(pin), x0 + px, y0 + py, w, h, False,
                          shape="round" if rnd == 100 else "rect"))
    for n, x, y, drill, dia, shape in pk.pads:
        px, py = rot_xy(x, y, rot)
        pin = pad2pin.get(n)
        out.append(PadGeo(part.ref, n, pin, part.nets.get(pin), x0 + px, y0 + py, dia, dia, True,
                          drill, shape))
    return out


def courtyard(part):
    x0, y0, rot = PLACE[part.ref]
    a, b, c, d = COURT[part.pkg]
    pts = [rot_xy(x, y, rot) for x, y in ((a, b), (c, b), (c, d), (a, d))]
    return Polygon([(x0 + x, y0 + y) for x, y in pts])


def board_outline():
    return box(0, 0, BOARD_W, BOARD_H)


def placement_errors():
    errs = []
    P = parts()
    missing = set(P) - set(PLACE)
    extra = set(PLACE) - set(P)
    errs += [f"componente non piazzato: {r}" for r in sorted(missing)]
    errs += [f"piazzamento per componente inesistente: {r}" for r in sorted(extra)]
    if missing or extra:
        return errs
    cy = {r: courtyard(p) for r, p in P.items()}
    refs = sorted(cy)
    inner = board_outline().buffer(-0.3)
    for i, a in enumerate(refs):
        if not inner.contains(cy[a]) and a not in ("J1", "J3", "J4"):
            errs.append(f"{a} esce dal bordo scheda")
        for h in NPTH:
            if cy[a].distance(Point(h)) < NPTH_KEEPOUT - 1.5:
                errs.append(f"{a} troppo vicino al foro {h}")
        for b in refs[i + 1:]:
            if cy[a].intersection(cy[b]).area > 0.01:
                errs.append(f"sovrapposizione {a} / {b}")
    for r, p in P.items():
        for pd in pads_of(p):
            if not pd.net:
                continue
            dom = domain(pd.net)
            if not ZONES[dom].buffer(0.9).contains(Point(pd.x, pd.y)):
                errs.append(f"pad {r}.{pd.pad} ({pd.net}) fuori dalla zona {dom}")
    return errs
