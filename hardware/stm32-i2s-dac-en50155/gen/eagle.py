"""Esportazione in formato EAGLE XML (.sch), importabile in Altium Designer
(File > Import Wizard > EAGLE Projects and Design Files)."""
import re
from xml.sax.saxutils import quoteattr, escape
from model import rot_xy

LIB = "rail_audio"
LAYERS = [(1, "Top", 4), (16, "Bottom", 1), (17, "Pads", 2), (18, "Vias", 2), (19, "Unrouted", 6),
          (20, "Dimension", 15), (21, "tPlace", 7), (22, "bPlace", 7), (25, "tNames", 7),
          (26, "bNames", 7), (27, "tValues", 7), (28, "bValues", 7), (29, "tStop", 7),
          (30, "bStop", 7), (31, "tCream", 7), (32, "bCream", 7), (39, "tKeepout", 4),
          (41, "tRestrict", 4), (44, "Drills", 7), (45, "Holes", 7), (46, "Milling", 3),
          (51, "tDocu", 7), (52, "bDocu", 7), (90, "Modules", 5), (91, "Nets", 2),
          (92, "Busses", 1), (93, "Pins", 2), (94, "Symbols", 4), (95, "Names", 7),
          (96, "Values", 7), (97, "Info", 7), (98, "Guide", 6)]


def f(v):
    return f"{v:.4f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def a(**kw):
    return " ".join(f'{k.rstrip("_")}={quoteattr(f(v))}' for k, v in kw.items())


def ds_name(part):
    return re.sub(r"[^A-Za-z0-9_-]", "_", f"{part.sym.name}_{part.pkg}").upper()


def rot_attr(r):
    return f"R{r % 360}"


def dir_rot(d):
    return {(1, 0): "R0", (-1, 0): "R180", (0, 1): "R90", (0, -1): "R270"}[(round(d[0]), round(d[1]))]


def symbol_xml(sym):
    out = [f'<symbol name={quoteattr(sym.name)}>']
    for x1, y1, x2, y2, w in sym.lines:
        out.append(f'<wire {a(x1=x1, y1=y1, x2=x2, y2=y2, width=w, layer=94)}/>')
    for x1, y1, x2, y2 in sym.rects:
        out.append(f'<rectangle {a(x1=x1, y1=y1, x2=x2, y2=y2, layer=94)}/>')
    for x, y, r, w in sym.circles:
        out.append(f'<circle {a(x=x, y=y, radius=r, width=w, layer=94)}/>')
    for pts in sym.polys:
        out.append('<polygon width="0.1524" layer="94">' +
                   "".join(f'<vertex {a(x=x, y=y)}/>' for x, y in pts) + "</polygon>")
    for x, y, t, size, _al in sym.texts:
        out.append(f'<text {a(x=x, y=y, size=size, layer=94)}>{escape(t)}</text>')
    nx, ny = sym.name_pos
    vx, vy = sym.value_pos
    out.append(f'<text {a(x=nx, y=ny, size=1.778, layer=95)}>&gt;NAME</text>')
    out.append(f'<text {a(x=vx, y=vy, size=1.778, layer=96)}>&gt;VALUE</text>')
    for p in sym.pins:
        out.append(f'<pin {a(name=p.name, x=p.x, y=p.y, visible=p.visible, length=p.length, direction=p.direction, rot=p.rot)}/>')
    out.append("</symbol>")
    return "\n".join(out)


def package_xml(pk):
    out = [f'<package name={quoteattr(pk.name)}>', f"<description>{escape(pk.desc)}</description>"]
    for n, x, y, dx, dy, rnd in pk.smds:
        out.append(f'<smd {a(name=n, x=x, y=y, dx=dx, dy=dy, layer=1, roundness=rnd)}/>')
    for n, x, y, drill, dia, shape in pk.pads:
        out.append(f'<pad {a(name=n, x=x, y=y, drill=drill, diameter=dia, shape=shape)}/>')
    for x1, y1, x2, y2 in pk.lines:
        out.append(f'<wire {a(x1=x1, y1=y1, x2=x2, y2=y2, width=0.127, layer=21)}/>')
    out.append(f'<text {a(x=0, y=2.0, size=1.0, layer=25)}>&gt;NAME</text>')
    out.append(f'<text {a(x=0, y=-3.0, size=1.0, layer=27)}>&gt;VALUE</text>')
    out.append("</package>")
    return "\n".join(out)


def export(sheets, packages, path, title):
    parts = [p for sh in sheets for p in sh.parts]
    syms, devs, pkgs = {}, {}, {}
    for p in parts:
        syms[p.sym.name] = p.sym
        pkgs[p.pkg] = packages[p.pkg]
        devs[ds_name(p)] = p
    # verifica coerenza pin/pad
    for name, p in devs.items():
        pads = {s[0] for s in packages[p.pkg].smds} | {s[0] for s in packages[p.pkg].pads}
        for pin in p.sym.pins:
            if pin.pad not in pads:
                raise ValueError(f"{name}: pad {pin.pad} non presente nel package {p.pkg}")

    L = ['<?xml version="1.0" encoding="utf-8"?>', '<!DOCTYPE eagle SYSTEM "eagle.dtd">',
         '<eagle version="9.6.2">', "<drawing>",
         '<settings><setting alwaysvectorfont="no"/><setting verticaltext="up"/></settings>',
         '<grid distance="0.1" unitdist="inch" unit="inch" style="lines" multiple="1" display="no" '
         'altdistance="0.01" altunitdist="inch" altunit="inch"/>', "<layers>"]
    for n, name, col in LAYERS:
        L.append(f'<layer {a(number=n, name=name, color=col, fill=1, visible="yes", active="yes")}/>')
    L += ["</layers>", '<schematic xreflabel="%F%N/%S.%C%R" xrefpart="/%S.%C%R">',
          f"<description>{escape(title)}</description>", "<libraries>",
          f'<library name="{LIB}">',
          "<description>Libreria generata per il progetto. Footprint PRELIMINARI: "
          "sostituirli con quelli validati della libreria aziendale Altium.</description>",
          "<packages>"]
    L += [package_xml(pk) for pk in pkgs.values()]
    L.append("</packages><symbols>")
    L += [symbol_xml(s) for s in syms.values()]
    L.append("</symbols><devicesets>")
    for name, p in sorted(devs.items()):
        prefix = re.match(r"[A-Z]+", p.ref).group(0)
        L.append(f'<deviceset name="{name}" prefix="{prefix}" uservalue="yes">')
        L.append(f'<gates><gate name="G$1" symbol={quoteattr(p.sym.name)} x="0" y="0"/></gates>')
        L.append(f'<devices><device name="" package={quoteattr(p.pkg)}><connects>')
        for pin in p.sym.pins:
            L.append(f'<connect gate="G$1" pin={quoteattr(pin.name)} pad={quoteattr(pin.pad)}/>')
        L.append('</connects><technologies><technology name=""/></technologies></device></devices>')
        L.append("</deviceset>")
    L += ["</devicesets>", "</library>", "</libraries>", "<attributes/>", "<variantdefs/>",
          '<classes><class number="0" name="default" width="0" drill="0"/></classes>', "<parts>"]
    for p in parts:
        L.append(f'<part {a(name=p.ref, library=LIB, deviceset=ds_name(p), device="", value=p.value)}>')
        for k, v in p.attrs.items():
            L.append(f'<attribute {a(name=k.upper(), value=v)}/>')
        L.append("</part>")
    L += ["</parts>", "<sheets>"]
    for sh in sheets:
        L.append(f"<sheet><description>{escape(sh.title)}</description><plain>")
        for x0, y0, x1, y1, t in sh.frames:
            for xa, ya, xb, yb in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)):
                L.append(f'<wire {a(x1=xa, y1=ya, x2=xb, y2=yb, width=0.1524, layer=97, style="shortdash")}/>')
            L.append(f'<text {a(x=x0 + 1.27, y=y1 - 2.8, size=1.778, layer=97)}>{escape(t)}</text>')
        for x, y, t, size in sh.notes:
            L.append(f'<text {a(x=x, y=y, size=size, layer=97)}>{escape(t)}</text>')
        L.append("</plain><instances>")
        for p in sh.parts:
            L.append(f'<instance {a(part=p.ref, gate="G$1", x=p.x, y=p.y, smashed="yes", rot=rot_attr(p.rot))}>')
            (nx, ny), (vx, vy) = text_positions(p)
            L.append(f'<attribute {a(name="NAME", x=nx, y=ny, size=1.778, layer=95)}/>')
            L.append(f'<attribute {a(name="VALUE", x=vx, y=vy, size=1.778, layer=96)}/>')
            L.append("</instance>")
        L.append("</instances><busses/><nets>")
        for net, segs in net_segments(sh).items():
            L.append(f'<net name={quoteattr(net)} class="0">')
            for sg in segs:
                L.append("<segment>")
                for p, pin in sg["pins"]:
                    L.append(f'<pinref {a(part=p.ref, gate="G$1", pin=pin.name)}/>')
                for (x1, y1), (x2, y2) in sg["wires"]:
                    L.append(f'<wire {a(x1=x1, y1=y1, x2=x2, y2=y2, width=0.1524, layer=91)}/>')
                if sg["label"]:
                    (x2, y2), d = sg["label"]
                    L.append(f'<label {a(x=x2, y=y2, size=1.778, layer=95, rot=dir_rot(d))}/>')
                L.append("</segment>")
            L.append("</net>")
        L.append("</nets></sheet>")
    L += ["</sheets>", "</schematic>", "</drawing>", "</eagle>"]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")


def text_positions(p):
    """Posizione (assoluta, orizzontale) di designatore e valore."""
    if p.sym.box:
        x0, y0, x1, y1 = p.sym.box_rect
        return (p.x + x0, p.y + y1 + 1.0), (p.x + x0, p.y + y0 - 2.8)
    if p.rot in (90, 270):
        return (p.x + 2.0, p.y + 0.6), (p.x + 2.0, p.y - 2.2)
    nx, ny = p.sym.name_pos
    vx, vy = p.sym.value_pos
    return (p.x + nx, p.y + ny), (p.x + vx, p.y + vy)


WIRED = set()   # net a 2 pin allineati: disegnate con un filo diretto (senza etichette)


def net_segments(sheet):
    """Restituisce {net: [segmento]}; segmento = dict(pins, wires, label).
    Default: per ogni pin un tratto di filo verso l'esterno + etichetta di net.
    Net in WIRED con esattamente due pin allineati sul foglio: un unico filo diretto."""
    raw = {}
    for p in sheet.parts:
        for pin in p.sym.pins:
            net = p.nets.get(pin.name)
            if net:
                raw.setdefault(net, []).append((p, pin))
    nets = {}
    for net, conns in raw.items():
        if net in WIRED and len(conns) == 2:
            (pa, qa), (pb, qb) = conns
            a1, b1 = pa.pin_abs(qa), pb.pin_abs(qb)
            if a1[0] == b1[0] or a1[1] == b1[1]:
                nets[net] = [dict(pins=conns, wires=[(a1, b1)], label=None)]
                continue
        segs = []
        for p, pin in conns:
            x1, y1 = p.pin_abs(pin)
            d = p.pin_dir(pin)
            x2, y2 = round(x1 + d[0] * p.stub, 4), round(y1 + d[1] * p.stub, 4)
            segs.append(dict(pins=[(p, pin)], wires=[((x1, y1), (x2, y2))], label=((x2, y2), d)))
        nets[net] = segs
    return nets
