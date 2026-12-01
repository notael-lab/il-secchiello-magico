"""Modello dati dello schema: simboli, footprint, componenti, fogli e net.

Tutte le coordinate sono in millimetri, origine in basso a sinistra (come EAGLE).
G = passo griglia 0.1" = 2.54 mm: tutti i punti di connessione cadono sulla griglia.
"""
from dataclasses import dataclass, field

G = 2.54


def g(n):
    return round(n * G, 4)


# ---------------------------------------------------------------- simboli
@dataclass
class Pin:
    name: str          # nome univoco nel simbolo (EAGLE usa "@n" per i duplicati)
    pad: str           # numero pad / designatore pin
    x: float           # punto di connessione (estremità esterna)
    y: float
    rot: str           # R0: il pin si estende verso +x (pin sul lato sinistro)
    length: str = "middle"   # point/short/middle/long
    direction: str = "pas"   # nc in out io oc pwr pas hiz sup
    visible: str = "both"

    @property
    def label(self):
        return self.name.split("@")[0]

    @property
    def length_mm(self):
        return {"point": 0, "short": G, "middle": 2 * G, "long": 3 * G}[self.length]


@dataclass
class Symbol:
    name: str
    pins: list
    lines: list = field(default_factory=list)      # (x1,y1,x2,y2,width)
    rects: list = field(default_factory=list)      # (x1,y1,x2,y2)
    circles: list = field(default_factory=list)    # (x,y,r,width) width 0 = pieno
    polys: list = field(default_factory=list)      # [(x,y),...]  pieni
    texts: list = field(default_factory=list)      # (x,y,text,size,align)
    name_pos: tuple = (0, 0)
    value_pos: tuple = (0, 0)
    box: bool = False                              # simbolo "a scatola" (IC/connettore)


def _std_texts(sym, nx, ny, vx, vy):
    sym.name_pos = (nx, ny)
    sym.value_pos = (vx, vy)
    return sym


def sym_two_pin(name, kind):
    """Simboli a due terminali, orizzontali, pin a x = -5.08 / +5.08."""
    p1n, p2n = "1", "2"
    if kind in ("D", "SCHOTTKY", "LED", "TVSU"):
        p1n, p2n = "A", "K"
    pads = {"A": "2", "K": "1", "1": "1", "2": "2"}
    pins = [Pin(p1n, pads[p1n], -g(2), 0, "R0", "short", "pas", "off"),
            Pin(p2n, pads[p2n], g(2), 0, "R180", "short", "pas", "off")]
    s = Symbol(name, pins)
    w = 0.254
    if kind == "R":
        s.rects_outline = True
        s.lines += [(-g(1), -0.889, g(1), -0.889, w), (g(1), -0.889, g(1), 0.889, w),
                    (g(1), 0.889, -g(1), 0.889, w), (-g(1), 0.889, -g(1), -0.889, w)]
    elif kind in ("C", "CP"):
        s.lines += [(-g(1), 0, -0.508, 0, 0.1524), (0.508, 0, g(1), 0, 0.1524),
                    (-0.508, -1.778, -0.508, 1.778, 0.4064)]
        if kind == "C":
            s.lines.append((0.508, -1.778, 0.508, 1.778, 0.4064))
        else:
            s.rects.append((0.508, -1.778, 1.016, 1.778))
            s.texts.append((-2.3, 1.0, "+", 1.27, "center"))
    elif kind == "FB":
        s.rects.append((-g(1), -0.762, g(1), 0.762))
    elif kind == "FUSE":
        s.lines += [(-g(1), -0.762, g(1), -0.762, w), (g(1), -0.762, g(1), 0.762, w),
                    (g(1), 0.762, -g(1), 0.762, w), (-g(1), 0.762, -g(1), -0.762, w),
                    (-g(1), 0, g(1), 0, 0.1524)]
    elif kind in ("D", "SCHOTTKY", "LED", "TVSU"):
        s.lines += [(-g(1), 0, -1.27, 0, 0.1524), (1.27, 0, g(1), 0, 0.1524),
                    (1.27, -1.27, 1.27, 1.27, w)]
        s.polys.append([(-1.27, 1.27), (-1.27, -1.27), (1.27, 0)])
        if kind == "SCHOTTKY":
            s.lines += [(1.27, 1.27, 1.778, 1.27, w), (1.778, 1.27, 1.778, 0.762, w),
                        (1.27, -1.27, 0.762, -1.27, w), (0.762, -1.27, 0.762, -0.762, w)]
        if kind == "TVSU":
            s.lines += [(1.27, 1.27, 1.778, 1.778, w), (1.27, -1.27, 0.762, -1.778, w)]
        if kind == "LED":
            for dx in (0, 1.016):
                s.lines.append((-0.254 + dx, 1.524, 0.762 + dx, 2.794, 0.1524))
                s.polys.append([(0.762 + dx, 2.794), (0.25 + dx, 2.55), (0.55 + dx, 2.25)])
    elif kind == "TVSB":
        s.lines += [(-g(1), 0, -2.286, 0, 0.1524), (2.286, 0, g(1), 0, 0.1524),
                    (0, -1.27, 0, 1.27, w), (0, 1.27, 0.508, 1.778, w), (0, -1.27, -0.508, -1.778, w)]
        s.polys.append([(-2.286, 1.27), (-2.286, -1.27), (0, 0)])
        s.polys.append([(2.286, 1.27), (2.286, -1.27), (0, 0)])
    return _std_texts(s, -g(1), 1.6, -g(1), -3.2)


def sym_box(name, left=(), right=(), top=(), bottom=(), width=None, pin_len="middle",
            show_pad=True, title=None):
    """Simbolo rettangolare. left/right: liste di (nome, pad, dir) oppure None per uno spazio."""
    rows = max(len(left), len(right), 1)
    height = g(rows + 1)
    if height / G % 2:
        height += G
    if width is None:
        longest = max([len(p[0].split("@")[0]) for p in list(left) + list(right) if p] + [4])
        width = g(2 * ((longest * 0.55 * 2 + 3) // (2 * G) + 1))
        width = max(width, g(max(len(top), len(bottom)) * 2 + 2), g(6))
    if width / G % 2:
        width += G
    x0, x1 = -width / 2, width / 2
    y1 = height / 2
    y0 = -height / 2
    ln = {"short": G, "middle": 2 * G, "long": 3 * G}[pin_len]
    pins = []
    for i, p in enumerate(left):
        if p:
            pins.append(Pin(p[0], p[1], x0 - ln, y1 - g(i + 1), "R0", pin_len, p[2],
                            "both" if show_pad else "pin"))
    for i, p in enumerate(right):
        if p:
            pins.append(Pin(p[0], p[1], x1 + ln, y1 - g(i + 1), "R180", pin_len, p[2],
                            "both" if show_pad else "pin"))
    for i, p in enumerate(top):
        if p:
            pins.append(Pin(p[0], p[1], x0 + g(i * 2 + 2), y1 + ln, "R270", pin_len, p[2],
                            "both" if show_pad else "pin"))
    for i, p in enumerate(bottom):
        if p:
            pins.append(Pin(p[0], p[1], x0 + g(i * 2 + 2), y0 - ln, "R90", pin_len, p[2],
                            "both" if show_pad else "pin"))
    s = Symbol(name, pins, box=True)
    s.lines += [(x0, y0, x1, y0, 0.4064), (x1, y0, x1, y1, 0.4064),
                (x1, y1, x0, y1, 0.4064), (x0, y1, x0, y0, 0.4064)]
    s.box_rect = (x0, y0, x1, y1)
    return _std_texts(s, x0, y1 + 1.0, x0, y0 - 2.8)


def sym_testpoint(name):
    s = Symbol(name, [Pin("TP", "1", 0, -g(1), "R90", "short", "pas", "off")])
    s.circles.append((0, 0.762, 0.762, 0.254))
    return _std_texts(s, 1.524, 0.5, 1.524, -1.5)


def sym_mh(name):
    s = Symbol(name, [Pin("PE", "1", 0, -g(1), "R90", "short", "pas", "off")])
    s.circles += [(0, 1.27, 1.27, 0.254), (0, 1.27, 0.5, 0.254)]
    return _std_texts(s, 2.0, 1.0, 2.0, -1.0)


def sym_crystal4(name):
    pins = [Pin("1", "1", -g(3), 0, "R0", "short", "pas", "off"),
            Pin("3", "3", g(3), 0, "R180", "short", "pas", "off"),
            Pin("GND@2", "2", -g(1), -g(3), "R90", "short", "pas", "off"),
            Pin("GND@4", "4", g(1), -g(3), "R90", "short", "pas", "off")]
    s = Symbol(name, pins)
    s.lines += [(-g(2), 0, -1.27, 0, 0.1524), (1.27, 0, g(2), 0, 0.1524),
                (-1.27, -1.524, -1.27, 1.524, 0.254), (1.27, -1.524, 1.27, 1.524, 0.254),
                (-0.762, -1.778, 0.762, -1.778, 0.254), (0.762, -1.778, 0.762, 1.778, 0.254),
                (0.762, 1.778, -0.762, 1.778, 0.254), (-0.762, 1.778, -0.762, -1.778, 0.254),
                (-g(1), -g(2), -g(1), -2.794, 0.1524), (g(1), -g(2), g(1), -2.794, 0.1524),
                (-g(1), -2.794, g(1), -2.794, 0.1524)]
    return _std_texts(s, -g(3), 2.5, g(1.5), -g(2.5))


def sym_cmc(name):
    """Induttanza di modo comune 4 pin: 1->4 e 2->3."""
    pins = [Pin("1", "1", -g(4), g(1), "R0", "short", "pas", "both"),
            Pin("2", "2", -g(4), -g(1), "R0", "short", "pas", "both"),
            Pin("4", "4", g(4), g(1), "R180", "short", "pas", "both"),
            Pin("3", "3", g(4), -g(1), "R180", "short", "pas", "both")]
    s = Symbol(name, pins)
    for yy in (g(1), -g(1)):
        s.lines += [(-g(3), yy, -g(2), yy, 0.1524), (g(2), yy, g(3), yy, 0.1524)]
        for k in range(4):
            xa = -g(2) + k * g(1)
            # gobbe della bobina approssimate con 3 segmenti
            s.lines += [(xa, yy, xa + 0.635, yy + (0.9 if yy > 0 else -0.9), 0.254),
                        (xa + 0.635, yy + (0.9 if yy > 0 else -0.9), xa + g(1), yy, 0.254)]
    s.lines += [(-g(2), 0.3, g(2), 0.3, 0.254), (-g(2), -0.3, g(2), -0.3, 0.254)]
    s.circles += [(-g(2.4), g(1.6), 0.3, 0), (-g(2.4), -g(0.4), 0.3, 0)]
    return _std_texts(s, -g(3), g(2.6), -g(3), -g(3.2))


# ---------------------------------------------------------------- footprint
@dataclass
class Package:
    name: str
    smds: list = field(default_factory=list)   # (name,x,y,dx,dy,roundness)
    pads: list = field(default_factory=list)   # (name,x,y,drill,diameter,shape)
    lines: list = field(default_factory=list)  # silkscreen (x1,y1,x2,y2)
    desc: str = ""


def pk_chip(name, pitch, pw, ph, bx, by):
    p = Package(name, desc=f"Chip {name}")
    p.smds = [("1", -pitch / 2, 0, pw, ph, 0), ("2", pitch / 2, 0, pw, ph, 0)]
    p.lines = [(-bx, by, bx, by), (-bx, -by, bx, -by)]
    return p


def pk_two_terminal_diode(name, pitch, pw, ph, bx, by):
    p = pk_chip(name, pitch, pw, ph, bx, by)
    p.lines.append((-bx, -by, -bx, by))   # lato catodo (pad 1)
    return p


def pk_sot23(name, n):
    p = Package(name, desc=f"{name}")
    xs = (-0.95, 0, 0.95)
    p.smds += [(str(i + 1), xs[i], -1.3, 0.6, 1.1, 0) for i in range(3)]
    if n == 3:
        p.smds = [("1", -0.95, -1.1, 0.8, 0.9, 0), ("2", 0.95, -1.1, 0.8, 0.9, 0),
                  ("3", 0, 1.1, 0.8, 0.9, 0)]
    elif n == 5:
        p.smds += [("4", 0.95, 1.3, 0.6, 1.1, 0), ("5", -0.95, 1.3, 0.6, 1.1, 0)]
    elif n == 6:
        p.smds += [("4", 0.95, 1.3, 0.6, 1.1, 0), ("5", 0, 1.3, 0.6, 1.1, 0),
                   ("6", -0.95, 1.3, 0.6, 1.1, 0)]
    p.lines = [(-1.45, -0.7, 1.45, -0.7), (-1.45, 0.7, 1.45, 0.7)]
    return p


def pk_gullwing(name, n_side_pairs, pitch, span, pw, ph, body):
    """SOIC/TSSOP: pin 1..n/2 a sinistra dall'alto, poi destra dal basso."""
    n = n_side_pairs
    p = Package(name, desc=name)
    top = (n / 2 - 1) * pitch / 2
    for i in range(n // 2):
        p.smds.append((str(i + 1), -span / 2, top - i * pitch, pw, ph, 0))
        p.smds.append((str(n - i), span / 2, top - i * pitch, pw, ph, 0))
    bx, by = body
    p.lines = [(-bx, -by, bx, -by), (bx, -by, bx, by), (bx, by, -bx, by), (-bx, by, -bx, -by)]
    return p


def pk_qfp(name, n, pitch, span, pw, ph, body):
    per = n // 4
    p = Package(name, desc=name)
    off = (per - 1) * pitch / 2
    for i in range(per):
        p.smds.append((str(i + 1), -span / 2, off - i * pitch, pw, ph, 0))            # sinistra
        p.smds.append((str(per + i + 1), -off + i * pitch, -span / 2, ph, pw, 0))      # basso
        p.smds.append((str(2 * per + i + 1), span / 2, -off + i * pitch, pw, ph, 0))   # destra
        p.smds.append((str(3 * per + i + 1), off - i * pitch, span / 2, ph, pw, 0))    # alto
    b = body / 2
    p.lines = [(-b, -b, b, -b), (b, -b, b, b), (b, b, -b, b), (-b, b, -b, -b)]
    return p


def pk_header_tht(name, n, pitch, drill, dia, rows=1, row_pitch=0.0):
    p = Package(name, desc=name)
    for i in range(n):
        p.pads.append((str(i + 1), i * pitch, 0, drill, dia, "square" if i == 0 else "round"))
    p.lines = [(-pitch / 2 - 1, -4, (n - 0.5) * pitch + 1, -4), (-pitch / 2 - 1, 4, (n - 0.5) * pitch + 1, 4)]
    return p


def pk_dip24_module(name, present):
    p = Package(name, desc="Modulo DC/DC DIP-24 (2.0 x 1.0 in), file 15.24 mm")
    for pin in present:
        if pin <= 12:
            x, y = (pin - 1) * 2.54 - 13.97, -7.62
        else:
            x, y = (24 - pin) * 2.54 - 13.97, 7.62
        p.pads.append((str(pin), x, y, 1.0, 1.8, "square" if pin == 1 else "round"))
    p.lines = [(-16.0, -12.7, 16.0, -12.7), (16.0, -12.7, 16.0, 12.7),
               (16.0, 12.7, -16.0, 12.7), (-16.0, 12.7, -16.0, -12.7)]
    return p


def build_packages():
    P = {}
    P["C0603"] = pk_chip("C0603", 1.6, 0.9, 0.95, 0.4, 0.6)
    P["R0603"] = pk_chip("R0603", 1.6, 0.9, 0.95, 0.4, 0.6)
    P["C0805"] = pk_chip("C0805", 1.9, 1.0, 1.45, 0.5, 0.85)
    P["R0805"] = pk_chip("R0805", 1.9, 1.0, 1.45, 0.5, 0.85)
    P["C1206"] = pk_chip("C1206", 2.9, 1.15, 1.8, 1.0, 1.1)
    P["R1206"] = pk_chip("R1206", 2.9, 1.15, 1.8, 1.0, 1.1)
    P["C1210"] = pk_chip("C1210", 2.9, 1.15, 2.7, 1.0, 1.55)
    P["C1812"] = pk_chip("C1812", 4.2, 1.3, 3.4, 1.6, 1.9)
    P["LED0805"] = pk_two_terminal_diode("LED0805", 1.9, 1.0, 1.45, 0.5, 0.85)
    P["FB0603"] = pk_chip("FB0603", 1.6, 0.9, 0.95, 0.4, 0.6)
    P["SMA"] = pk_two_terminal_diode("SMA", 4.0, 2.5, 1.7, 2.3, 1.5)
    P["SMC"] = pk_two_terminal_diode("SMC", 6.8, 2.5, 3.3, 3.6, 3.2)
    P["SOD323"] = pk_two_terminal_diode("SOD323", 2.3, 0.6, 0.5, 0.9, 0.7)
    P["FUSE2410"] = pk_chip("FUSE2410", 5.3, 2.0, 2.9, 2.5, 1.6)
    P["CAP_SMD_10X10"] = pk_chip("CAP_SMD_10X10", 8.0, 4.0, 1.6, 5.3, 5.3)
    P["SOT23-5"] = pk_sot23("SOT23-5", 5)
    P["SOT23-6"] = pk_sot23("SOT23-6", 6)
    P["TSSOP20"] = pk_gullwing("TSSOP20", 20, 0.65, 5.8, 1.5, 0.4, (2.2, 3.25))
    P["LQFP64"] = pk_qfp("LQFP64_10X10", 64, 0.5, 11.4, 1.5, 0.3, 10.0)
    xt = Package("XTAL3225", desc="Quarzo SMD 3.2x2.5 mm 4 pad")
    xt.smds = [("1", -1.1, -0.8, 1.4, 1.15, 0), ("2", 1.1, -0.8, 1.4, 1.15, 0),
               ("3", 1.1, 0.8, 1.4, 1.15, 0), ("4", -1.1, 0.8, 1.4, 1.15, 0)]
    P["XTAL3225"] = xt
    cm = Package("CMC_SMD_4", desc="Induttanza modo comune SMD 4 pad (corpo circa 10x9 mm)")
    cm.smds = [("1", -4.3, 2.5, 2.2, 1.8, 0), ("2", -4.3, -2.5, 2.2, 1.8, 0),
               ("3", 4.3, -2.5, 2.2, 1.8, 0), ("4", 4.3, 2.5, 2.2, 1.8, 0)]
    P["CMC_SMD_4"] = cm
    cu = Package("CMC_0805_4", desc="Induttanza modo comune USB 0805 4 pad")
    cu.smds = [("1", -0.9, 0.45, 0.7, 0.4, 0), ("2", -0.9, -0.45, 0.7, 0.4, 0),
               ("3", 0.9, -0.45, 0.7, 0.4, 0), ("4", 0.9, 0.45, 0.7, 0.4, 0)]
    P["CMC_0805_4"] = cu
    tp = Package("TP_1.5", desc="Test point SMD diametro 1.5 mm")
    tp.smds = [("1", 0, 0, 1.5, 1.5, 100)]
    P["TP_1.5"] = tp
    P["TB3_5.08"] = pk_header_tht("TB3_5.08", 3, 5.08, 1.3, 2.4)
    P["TB2_5.08"] = pk_header_tht("TB2_5.08", 2, 5.08, 1.3, 2.6)
    P["R2512"] = pk_chip("R2512", 6.1, 1.4, 3.4, 2.0, 1.8)
    dc = Package("CAP_DISC_7.5", desc="Condensatore ceramico a disco THT, passo 7.5 mm (Y2)")
    dc.pads = [("1", -3.75, 0, 0.9, 1.8, "round"), ("2", 3.75, 0, 0.9, 1.8, "round")]
    dc.lines = [(-5.0, -2.5, 5.0, -2.5), (-5.0, 2.5, 5.0, 2.5)]
    P["CAP_DISC_7.5"] = dc
    mh = Package("MH_3.2_PE", desc="Foro di fissaggio M3 metallizzato, collegato a PE (cassa)")
    mh.pads = [("1", 0, 0, 3.2, 6.5, "round")]
    P["MH_3.2_PE"] = mh
    P["TB3_3.81"] = pk_header_tht("TB3_3.81", 3, 3.81, 1.2, 2.0)
    sw = Package("SWD_2X5_1.27", desc="Header 2x5 passo 1.27 mm SMD (Cortex Debug)")
    for i in range(5):
        sw.smds.append((str(2 * i + 1), -1.95, 2.54 - i * 1.27, 2.4, 0.76, 0))
        sw.smds.append((str(2 * i + 2), 1.95, 2.54 - i * 1.27, 2.4, 0.76, 0))
    P["SWD_2X5_1.27"] = sw
    ub = Package("USB_B_THT", desc="Connettore USB tipo B femmina THT (verificare su datasheet)")
    ub.pads = [("1", 1.25, 0, 0.92, 1.6, "square"), ("2", -1.25, 0, 0.92, 1.6, "round"),
               ("3", -1.25, 2.0, 0.92, 1.6, "round"), ("4", 1.25, 2.0, 0.92, 1.6, "round"),
               ("5", -6.02, 4.71, 2.3, 3.3, "round"), ("6", 6.02, 4.71, 2.3, 3.3, "round")]
    P["USB_B_THT"] = ub
    P["DIP24_MOD"] = pk_dip24_module("DIP24_MOD", [1, 2, 3, 14, 16, 22, 23])
    return P


# ---------------------------------------------------------------- componenti/foglio
def rot_xy(x, y, rot):
    if rot == 90:
        return -y, x
    if rot == 180:
        return -x, -y
    if rot == 270:
        return y, -x
    return x, y


@dataclass
class Part:
    ref: str
    sym: Symbol
    pkg: str
    value: str
    x: float
    y: float
    rot: int = 0                 # 0/90/180/270 (antiorario)
    attrs: dict = field(default_factory=dict)
    nets: dict = field(default_factory=dict)   # nome pin -> net
    sheet: int = 0
    stub: float = G               # lunghezza tratto di filo verso l'etichetta

    def pin_abs(self, pin):
        x, y = rot_xy(pin.x, pin.y, self.rot)
        return round(self.x + x, 4), round(self.y + y, 4)

    def pin_dir(self, pin):
        """Direzione uscente dal corpo verso l'esterno."""
        d = {"R0": (-1, 0), "R180": (1, 0), "R90": (0, -1), "R270": (0, 1)}[pin.rot]
        return rot_xy(d[0], d[1], self.rot)


@dataclass
class Sheet:
    number: int
    title: str
    parts: list = field(default_factory=list)
    notes: list = field(default_factory=list)   # (x,y,text,size,bold)
    frames: list = field(default_factory=list)  # (x0,y0,x1,y1,title)
