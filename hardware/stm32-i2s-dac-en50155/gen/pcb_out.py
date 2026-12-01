"""Uscite del PCB: scheda EAGLE XML (.brd, importabile in Altium) e anteprima PDF."""
import math
from xml.sax.saxutils import escape, quoteattr

from shapely.geometry import box
from shapely.ops import unary_union

import design as D
import pcb_board as B
from eagle import a, package_xml, LAYERS as SCH_LAYERS
from pdf import Pdf, W, H, C_NOTE, C_FRAME

EXTRA_LAYERS = [(2, "Route2", 1), (15, "Route15", 4), (41, "tRestrict", 4), (42, "bRestrict", 1),
                (43, "vRestrict", 2)]
LAYER_NO = {0: 1, 1: 16}


def _poly_vertices(g):
    g = g.buffer(0)
    geoms = list(getattr(g, "geoms", [g]))
    out = []
    for p in geoms:
        coords = list(p.exterior.coords)[:-1]
        out.append(coords)
    return out


def isolation_gaps():
    """Aree di separazione tra i domini (nessun rame su nessun layer)."""
    board = B.board_outline()
    return board.difference(unary_union(list(B.ZONES.values())))


def export_brd(res, path, title):
    parts = B.parts()
    pk_used = {p.pkg: D.PACKAGES[p.pkg] for p in parts.values()}
    L = ['<?xml version="1.0" encoding="utf-8"?>', '<!DOCTYPE eagle SYSTEM "eagle.dtd">',
         '<eagle version="9.6.2">', "<drawing>",
         '<settings><setting alwaysvectorfont="no"/><setting verticaltext="up"/></settings>',
         '<grid distance="0.125" unitdist="mm" unit="mm" style="lines" multiple="1" display="no" '
         'altdistance="0.025" altunitdist="mm" altunit="mm"/>', "<layers>"]
    layers = sorted(set(SCH_LAYERS) | set(EXTRA_LAYERS))
    for n, name, col in layers:
        L.append(f'<layer {a(number=n, name=name, color=col, fill=1, visible="yes", active="yes")}/>')
    L += ["</layers>", "<board>", "<plain>"]
    # contorno
    for x1, y1, x2, y2 in ((0, 0, B.BOARD_W, 0), (B.BOARD_W, 0, B.BOARD_W, B.BOARD_H),
                           (B.BOARD_W, B.BOARD_H, 0, B.BOARD_H), (0, B.BOARD_H, 0, 0)):
        L.append(f'<wire {a(x1=x1, y1=y1, x2=x2, y2=y2, width=0.1, layer=20)}/>')
    for hx, hy in B.NPTH:
        L.append(f'<hole {a(x=hx, y=hy, drill=B.NPTH_DRILL)}/>')
        for lay in (41, 42, 43):
            L.append(f'<circle {a(x=hx, y=hy, radius=B.NPTH_KEEPOUT / 2 + 0.0, width=B.NPTH_KEEPOUT, layer=lay)}/>')
    # barriere di isolamento: divieto di rame e via
    for verts in _poly_vertices(isolation_gaps()):
        for lay in (41, 42, 43):
            L.append(f'<polygon width="0.1" layer="{lay}">' +
                     "".join(f'<vertex {a(x=round(x, 4), y=round(y, 4))}/>' for x, y in verts) + "</polygon>")
    L.append(f'<text {a(x=2, y=-4, size=1.5, layer=51)}>{escape(title)}</text>')
    L += ["</plain>", "<libraries>", f'<library name="{"rail_audio"}">', "<packages>"]
    L += [package_xml(pk) for pk in pk_used.values()]
    L += ["</packages>", "</library>", "</libraries>", "<attributes/>", "<variantdefs/>",
          '<classes><class number="0" name="default" width="0" drill="0"/></classes>',
          '<designrules name="EN50124_4L">',
          '<param name="layerSetup" value="(1+2*15+16)"/>',
          '<param name="mtCopper" value="0.035mm 0.035mm 0.035mm 0.035mm 0.035mm 0.035mm 0.035mm '
          '0.035mm 0.035mm 0.035mm 0.035mm 0.035mm 0.035mm 0.035mm 0.035mm 0.035mm"/>',
          '<param name="mdWireWire" value="0.2mm"/><param name="mdWirePad" value="0.2mm"/>',
          '<param name="mdWireVia" value="0.2mm"/><param name="mdPadPad" value="0.2mm"/>',
          '<param name="mdPadVia" value="0.2mm"/><param name="mdViaVia" value="0.2mm"/>',
          '<param name="mdCopperDimension" value="0.5mm"/>',
          '<param name="msWidth" value="0.25mm"/><param name="msDrill" value="0.3mm"/>',
          '</designrules>', "<autorouter/>", "<elements>"]
    for ref, p in sorted(parts.items()):
        x, y, rot = B.PLACE[ref]
        L.append(f'<element {a(name=ref, library="rail_audio", package=p.pkg, value=p.value, x=x, y=y, rot=f"R{rot}")}>')
        for k, v in p.attrs.items():
            L.append(f'<attribute {a(name=k.upper(), value=v, display="off")}/>')
        L.append("</element>")
    L += ["</elements>", "<signals>"]
    pads = [pd for p in parts.values() for pd in B.pads_of(p)]
    nets = sorted({pd.net for pd in pads if pd.net})
    from pcb_drc import planes
    pl = planes(res)
    for net in nets:
        nc = B.netclass(net)
        L.append(f'<signal name={quoteattr(net)}>')
        for pd in pads:
            if pd.net == net:
                L.append(f'<contactref {a(element=pd.part, pad=pd.pad)}/>')
        for t in res.tracks:
            if t.net == net:
                for (x1, y1), (x2, y2) in zip(t.pts, t.pts[1:]):
                    L.append(f'<wire {a(x1=round(x1, 4), y1=round(y1, 4), x2=round(x2, 4), y2=round(y2, 4), width=t.width, layer=LAYER_NO[t.layer])}/>')
        for v in res.vias:
            if v.net == net:
                L.append(f'<via {a(x=round(v.x, 4), y=round(v.y, 4), extent="1-16", drill=v.drill, diameter=v.d)}/>')
        if net in B.PLANE_NETS:
            lay = 2 if B.PLANE_NETS[net] == 1 else 15
            region = B.ZONES[B.domain(net)].intersection(B.board_outline().buffer(-B.EDGE_CLR))
            iso = 0.6 if B.domain(net) == "PRI" else 0.3
            for verts in _poly_vertices(region):
                L.append(f'<polygon {a(width=0.3, layer=lay, isolate=iso, rank=1, thermals="yes", pour="solid")}>' +
                         "".join(f'<vertex {a(x=round(x, 4), y=round(y, 4))}/>' for x, y in verts) + "</polygon>")
        L.append("</signal>")
    L += ["</signals>", "</board>", "</drawing>", "</eagle>"]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")


# ======================================================================= PDF
COL = {"L1": (0.80, 0.12, 0.12), "L4": (0.12, 0.30, 0.85), "L2": (0.15, 0.55, 0.30),
       "L3": (0.90, 0.55, 0.05), "PAD": (0.75, 0.55, 0.10), "SILK": (0.15, 0.15, 0.15),
       "VIA": (0.10, 0.55, 0.10)}
ZCOL = {"PRI": (1.0, 0.88, 0.80), "SEC": (0.85, 0.92, 1.0), "PE": (0.85, 1.0, 0.85)}


class BoardPdf(Pdf):
    S = 2.0
    OX, OY = 22.0, 62.0

    def T(self, x, y):
        return self.OX + x * self.S, self.OY + y * self.S

    def bpoly(self, g, fill, alpha=1.0, stroke=None, lw=0.2):
        c = self.c
        for p in getattr(g, "geoms", [g]):
            if p.is_empty or p.geom_type not in ("Polygon",):
                continue
            path = c.beginPath()
            for ring in [p.exterior] + list(p.interiors):
                pts = [self.T(x, y) for x, y in ring.coords]
                path.moveTo(*pts[0])
                for q in pts[1:]:
                    path.lineTo(*q)
                path.close()
            c.saveState()
            c.setFillColorRGB(*fill)
            c.setFillAlpha(alpha)
            if stroke:
                c.setStrokeColorRGB(*stroke)
                c.setLineWidth(lw)
            c.drawPath(path, stroke=1 if stroke else 0, fill=1, fillMode=0)
            c.restoreState()

    def track(self, pts, w, col, alpha=0.85):
        c = self.c
        c.saveState()
        c.setStrokeColorRGB(*col)
        c.setStrokeAlpha(alpha)
        c.setLineWidth(w * self.S)
        c.setLineCap(1)
        c.setLineJoin(1)
        path = c.beginPath()
        p0 = self.T(*pts[0])
        path.moveTo(*p0)
        for q in pts[1:]:
            path.lineTo(*self.T(*q))
        c.drawPath(path, stroke=1, fill=0)
        c.restoreState()

    def circle(self, x, y, r, col, fill=True, lw=0.2, alpha=1.0):
        c = self.c
        c.saveState()
        X, Y = self.T(x, y)
        c.setFillColorRGB(*col)
        c.setStrokeColorRGB(*col)
        c.setFillAlpha(alpha)
        c.setLineWidth(lw)
        c.circle(X, Y, r * self.S, stroke=0 if fill else 1, fill=1 if fill else 0)
        c.restoreState()

    def outline(self):
        self.bpoly(B.board_outline(), (0.97, 0.97, 0.94), 1.0, (0, 0, 0), 0.5)

    def holes(self):
        for hx, hy in B.NPTH:
            self.circle(hx, hy, B.NPTH_KEEPOUT, (0.6, 0.6, 0.6), fill=False, lw=0.2)
            self.circle(hx, hy, B.NPTH_DRILL / 2, (1, 1, 1))
            self.circle(hx, hy, B.NPTH_DRILL / 2, (0, 0, 0), fill=False, lw=0.3)

    def pads(self, layer, col=COL["PAD"]):
        for p in B.parts().values():
            for pd in B.pads_of(p):
                if layer == "L4" and not pd.tht:
                    continue
                self.bpoly(pd.poly(), col, 1.0)
                if pd.tht:
                    self.circle(pd.x, pd.y, pd.drill / 2, (1, 1, 1))

    def vias(self, res, col=COL["VIA"]):
        for v in res.vias:
            self.circle(v.x, v.y, v.d / 2, col)
            self.circle(v.x, v.y, v.drill / 2, (1, 1, 1))

    def silk(self, refs=True, values=False, size=1.1):
        c = self.c
        for ref, p in B.parts().items():
            cy = B.courtyard(p)
            self.bpoly(cy, (1, 1, 1), 0.0, COL["SILK"], 0.15)
            if refs:
                ct = cy.centroid
                x0, y0, x1, y1 = cy.bounds
                vertical = (y1 - y0) > (x1 - x0) * 1.6 and (x1 - x0) < 3
                X, Y = self.T(ct.x, ct.y)
                self.text(X + (0.8 if vertical else 0), Y - (0 if vertical else 0.8), ref, size * self.S / 1.6,
                          "SansB", (0, 0, 0), "center", 90 if vertical else 0)
                if values:
                    self.text(X, Y - 3.2, p.value, 0.8 * self.S / 1.6, "Sans", (0.3, 0.3, 0.3), "center")
            # marcatore pin 1 per IC e polarizzati
            if p.sym.box or p.sym.name in ("LED", "D", "SCHOTTKY", "TVSU", "CP"):
                pd1 = [pd for pd in B.pads_of(p) if pd.pad == "1"]
                if pd1:
                    self.circle(pd1[0].x, pd1[0].y, 0.25, (0, 0, 0))

    def scale_bar(self):
        x, y = self.T(0, -6)
        for k in range(0, 101, 10):
            X = self.T(k, 0)[0]
            self.line(X, y, X, y + 2, 0.3, (0, 0, 0))
            self.text(X, y - 3.2, f"{k}", 2.0, align="center")
        self.line(self.T(0, 0)[0], y, self.T(100, 0)[0], y, 0.3, (0, 0, 0))
        X, Y = self.T(-6, 0)
        for k in range(0, 101, 10):
            YY = self.T(0, k)[1]
            self.line(X, YY, X + 2, YY, 0.3, (0, 0, 0))
            self.text(X - 1, YY - 0.7, f"{k}", 2.0, align="right")
        self.line(X, self.T(0, 0)[1], X, self.T(0, 100)[1], 0.3, (0, 0, 0))

    def side_text(self, title, lines, y0=H - 24):
        x = 248
        self.text(x, y0, title, 4.2, "SansB")
        y = y0 - 9
        for ln in lines:
            if ln is None:
                y -= 2.5
                continue
            bold = ln.startswith("!")
            col = C_NOTE if ln.startswith("#") else (0.1, 0.1, 0.1)
            t = ln.lstrip("!#")
            self.text(x, y, t, 2.6 if ln.startswith("#") else 2.15, "SansB" if (bold or ln.startswith("#")) else "Sans", col)
            y -= 4.4 if ln.startswith("#") else 3.7
        return y

    def legend(self, entries, y):
        x = 248
        for col, label, kind in entries:
            X0 = x
            if kind == "line":
                self.c.setStrokeColorRGB(*col)
                self.c.setLineWidth(1.2)
                self.c.line(X0, y + 0.8, X0 + 8, y + 0.8)
            else:
                self.rect(X0, y - 0.6, X0 + 8, y + 2.2, 0.1, col, col)
            self.text(X0 + 11, y, label, 2.2)
            y -= 5
        return y


def make_pdf(res, rep, pl, stats, path, meta):
    pdf = BoardPdf(path, meta)
    pages = 8
    gaps = rep["gaps"]
    ok = not (rep["clearance"] or rep["domain"] or rep["unconnected"] or rep["edge"])

    def layer_page(n, title, side, draw):
        pdf.frame(title, n, pages)
        pdf.text(16, H - 22, title, 5.0, "SansB")
        pdf.outline()
        draw()
        pdf.holes()
        pdf.scale_bar()
        pdf.text(pdf.OX, pdf.OY + 203, "Vista dal lato componenti (top) - scala 2:1 - quote in mm", 2.4, color=C_NOTE)
        y = pdf.side_text(side[0], side[1])
        if len(side) > 2:
            pdf.legend(side[2], y - 4)
        pdf.c.showPage()

    # -------- pagina 1: riepilogo
    pdf.frame("Layout PCB - riepilogo", 1, pages)
    pdf.text(16, H - 24, "Layout PCB 100 x 100 mm, 4 layer - isolamento EN 50124-1", 6.0, "SansB")
    pdf.text(16, H - 33, "STM32F103RCT6 + PCM5102A-Q1, ingresso 24 VDC isolato (EN 50155), USB, LED di diagnostica", 3.2)
    # stackup
    y = H - 48
    pdf.text(16, y, "Stackup (spessore finito " + B.THICKNESS + ")", 3.2, "SansB", C_NOTE)
    y -= 7
    for lay, name, use, mat in B.STACKUP:
        if lay:
            col = {"L1": COL["L1"], "L2": COL["L2"], "L3": COL["L3"], "L4": COL["L4"]}[lay]
            pdf.rect(16, y - 1.2, 30, y + 2.8, 0.1, col, col)
            pdf.text(19, y, lay, 2.4, "SansB", (1, 1, 1))
            pdf.text(34, y, f"{name}: {use}", 2.3, "SansB")
            pdf.text(34, y - 3.6, mat, 2.0)
            y -= 9
        else:
            pdf.rect(16, y + 0.2, 30, y + 2.6, 0.1, (0.85, 0.8, 0.6), (0.93, 0.9, 0.75))
            pdf.text(34, y + 0.6, f"{name} {mat}", 2.0, color=(0.4, 0.35, 0.2))
            y -= 5.5
    y -= 4
    pdf.text(16, y, "Regole di progetto", 3.2, "SansB", C_NOTE)
    y -= 6
    rules = [("Segnale (secondario)", B.NC_SIG), ("Alimentazioni (+5V, +3V3A, VBUS)", B.NC_PWR),
             ("Primario 24 VDC", B.NC_PRI), ("PE (cassa)", B.NC_PE)]
    pdf.text(18, y, "Classe", 2.1, "SansB"); pdf.text(80, y, "Pista", 2.1, "SansB")
    pdf.text(100, y, "Isolamento", 2.1, "SansB"); pdf.text(124, y, "Via (diam./foro)", 2.1, "SansB")
    y -= 4.2
    for name, nc in rules:
        pdf.text(18, y, name, 2.1); pdf.text(80, y, f"{nc.width:.2f} mm", 2.1)
        pdf.text(100, y, f"{nc.clearance:.2f} mm", 2.1); pdf.text(124, y, f"{nc.via_d:.2f} / {nc.via_drill:.2f} mm", 2.1)
        y -= 4.2
    y -= 1
    for t in ["Piani interni: distanza dal rame di altre net 0.30 mm (secondario) / 0.60 mm (primario)",
              "Rame - bordo scheda >= 0.5 mm; fori M3 non metallizzati con area libera di 5 mm di raggio",
              "Nessuna via nei pad; SMD solo sul lato top (assemblaggio a singola faccia + THT)",
              "Finitura ENIG, solder mask verde LPI, serigrafia bianca, conformal coating classe PC2"]:
        pdf.text(18, y, t, 2.05)
        y -= 3.9
    # colonna destra: isolamento + DRC + statistiche
    x = 200
    y = H - 48
    pdf.text(x, y, "Isolamento EN 50124-1 (distanze in aria e superficiali)", 3.2, "SansB", C_NOTE)
    y -= 6
    names = {"PRI": "Primario (batteria 24 V)", "SEC": "Secondario (logica isolata)", "PE": "PE (cassa)"}
    for (da, db), need in B.GAPS.items():
        got = gaps.get((da, db), 0)
        pdf.text(x + 2, y, f"{names[da]}  <->  {names[db]}", 2.2, "SansB")
        pdf.text(x + 112, y, f"richiesta >= {need:.1f} mm", 2.2)
        pdf.text(x + 150, y, f"ottenuta {got:.2f} mm", 2.2, "SansB", (0, 0.5, 0) if got >= need - 0.01 else (0.8, 0, 0))
        y -= 4.4
    for t in ["Ipotesi: grado di inquinamento PD2 (scheda con conformal coating) o PD3 senza,",
              "materiale gruppo I (CTI >= 600), categoria di sovratensione OV2 sul circuito batteria,",
              "isolamento funzionale/base verso la cassa. Le distanze vanno confermate con le",
              "tabelle EN 50124-1 per la tensione nominale e la tensione di tenuta a impulso",
              "effettive del veicolo (24 V nominali, transitori secondo EN 50155 / EN 50121-3-2).",
              "Componenti che attraversano la barriera: U1 (DC/DC isolato), C1/C2/C9 (Y2) e R1:",
              "l'isolamento in quel punto è garantito dal componente certificato."]:
        pdf.text(x + 2, y, t, 2.0)
        y -= 3.7
    y -= 3
    pdf.text(x, y, "Verifica DRC (geometria esatta)", 3.2, "SansB", C_NOTE)
    y -= 6
    checks = [("Distanze tra net diverse (tutti i layer)", len(rep["clearance"])),
              ("Isolamento tra i domini", len(rep["domain"])),
              ("Connessioni mancanti", len(rep["unconnected"])),
              ("Rame vicino a bordo / fori", len(rep["edge"]))]
    for name, n in checks:
        pdf.text(x + 2, y, name, 2.2)
        pdf.text(x + 112, y, "OK" if n == 0 else f"{n} errori", 2.2, "SansB", (0, 0.5, 0) if n == 0 else (0.8, 0, 0))
        y -= 4.4
    y -= 3
    pdf.text(x, y, "Statistiche", 3.2, "SansB", C_NOTE)
    y -= 6
    tl = stats["tracce_mm"]
    for t in [f"Componenti: {stats['componenti']}   pad: {stats['pad']}   via: {stats['via']}",
              f"Lunghezza piste: L1 {tl.get('L1', 0) / 10:.1f} cm, L4 {tl.get('L4', 0) / 10:.1f} cm",
              "Piano L2: GND / VIN_RTN; piano L3: +3V3 / VIN_FILT",
              "Fori di fissaggio: 4 x M3 (MH1 metallizzato = PE, altri 3 non metallizzati)"]:
        pdf.text(x + 2, y, t, 2.2)
        y -= 4.0
    pdf.c.showPage()

    # -------- pagina 2: composito
    def draw_all():
        for lay in ("L2", "L3"):
            for net, g in pl[lay]:
                pdf.bpoly(g, COL[lay], 0.18)
        for t in res.tracks:
            if t.layer == 1:
                pdf.track(t.pts, t.width, COL["L4"], 0.75)
        pdf.pads("L1")
        for t in res.tracks:
            if t.layer == 0:
                pdf.track(t.pts, t.width, COL["L1"], 0.8)
        pdf.vias(res)
        pdf.silk(refs=True)
    layer_page(2, "Vista composita (tutti i layer)",
               ("Vista composita", ["#Tutti i layer sovrapposti", "Piani interni in trasparenza,",
                                    "piste top sopra le piste bottom.", None,
                                    "Il DC/DC U1 attraversa la barriera di",
                                    "isolamento: ingresso a sinistra (primario),",
                                    "uscita a destra (secondario)."],
                [(COL["L1"], "L1 Top - piste", "line"), (COL["L4"], "L4 Bottom - piste", "line"),
                 (COL["L2"], "L2 piano GND / VIN_RTN", "box"), (COL["L3"], "L3 piano +3V3 / VIN_FILT", "box"),
                 (COL["PAD"], "Pad", "box"), (COL["VIA"], "Via", "box")]), draw_all)

    def draw_top():
        pdf.pads("L1", COL["L1"])
        for t in res.tracks:
            if t.layer == 0:
                pdf.track(t.pts, t.width, COL["L1"], 1.0)
        pdf.vias(res, COL["L1"])
        pdf.silk(refs=True)
    layer_page(3, "L1 - Top (segnali e componenti)",
               ("L1 Top", ["#Rame lato componenti",
                           "Piste di segnale 0.25 mm, alimentazioni 0.40 mm,",
                           "primario 1.0 mm. Tutti i componenti SMD sono",
                           "sul lato top; serigrafia con contorno e sigla.", None,
                           "#Criteri di piazzamento",
                           "Ingresso 24 V in basso a sinistra (J1), filtro",
                           "e hold-up raccolti nella zona primaria.",
                           "MCU al centro, quarzo e condensatori vicino ai pin.",
                           "DAC a destra della MCU con piste I2S corte;",
                           "uscita audio J3 sul bordo destro, USB J4 sul",
                           "bordo superiore, LED in fila sul bordo superiore."]), draw_top)

    def draw_plane(lay):
        def f():
            for net, g in pl[lay]:
                pdf.bpoly(g, COL[lay], 0.85)
                c = g.representative_point()
                X, Y = pdf.T(c.x, c.y)
                pdf.text(X, Y, net, 5.0, "SansB", (1, 1, 1), "center")
            for v in res.vias:
                pdf.circle(v.x, v.y, v.drill / 2, (1, 1, 1))
            for p in B.parts().values():
                for pd in B.pads_of(p):
                    if pd.tht:
                        pdf.circle(pd.x, pd.y, pd.drill / 2, (1, 1, 1))
        return f
    layer_page(4, "L2 - Piano di massa",
               ("L2 GND", ["#Piano interno 1",
                           "Secondario: GND continuo sotto MCU, DAC e USB,",
                           "riferimento per tutte le piste del top.",
                           "Primario: VIN_RTN (ritorno batteria).", None,
                           "Le aree tra i piani sono le barriere di",
                           "isolamento: nessun rame su nessun layer.",
                           "I piani sono disegnati gia' con gli antipad;",
                           "in Altium vengono ricalcolati come Polygon Pour."]), draw_plane("L2"))
    layer_page(5, "L3 - Piano di alimentazione",
               ("L3 PWR", ["#Piano interno 2",
                           "Secondario: +3V3 (uscita di U2) per MCU,",
                           "DVDD del DAC, LED e pull-up.",
                           "Primario: VIN_FILT (uscita filtro EMI / hold-up).", None,
                           "+5V, +3V3A (DAC) e VBUS sono piste dedicate",
                           "sul top per tenere separata l'alimentazione",
                           "analogica da quella digitale."]), draw_plane("L3"))

    def draw_bot():
        pdf.pads("L4", COL["L4"])
        for t in res.tracks:
            if t.layer == 1:
                pdf.track(t.pts, t.width, COL["L4"], 1.0)
        pdf.vias(res, COL["L4"])
        for p in B.parts().values():
            pdf.bpoly(B.courtyard(p), (1, 1, 1), 0.0, (0.75, 0.75, 0.75), 0.1)
    layer_page(6, "L4 - Bottom (segnali)",
               ("L4 Bottom", ["#Rame lato saldature (vista dall'alto)",
                              "Usato solo per gli attraversamenti: le piste",
                              "bottom passano sopra il piano L3 e restano",
                              "corte. Nessun componente SMD sul bottom.", None,
                              "In grigio il contorno dei componenti del top",
                              "come riferimento."]), draw_bot)

    def draw_asm():
        pdf.pads("L1", (0.8, 0.8, 0.8))
        pdf.silk(refs=True, values=True)
    layer_page(7, "Disegno di assemblaggio (top)",
               ("Assemblaggio", ["#Lato componenti",
                                 "Contorno componente, sigla e valore.",
                                 "Punto nero = pin 1 / catodo / polo +.", None,
                                 "THT: J1, J3, J4, U1, C1, C2, C9 (saldatura",
                                 "a onda selettiva o manuale).",
                                 "Incollare (staking) C5, C6, U1, L1 e i",
                                 "connettori per urti e vibrazioni EN 61373."]), draw_asm)

    def draw_iso():
        for dname, g in B.ZONES.items():
            pdf.bpoly(g.intersection(B.board_outline()), ZCOL[dname], 1.0)
        pdf.bpoly(isolation_gaps(), (1, 1, 1), 1.0)
        for t in res.tracks:
            pdf.track(t.pts, t.width, (0.4, 0.4, 0.4), 0.5)
        pdf.pads("L1", (0.5, 0.5, 0.5))
        labels = {"PRI": (30, 22), "SEC": (75, 52), "PE": (3.2, 40)}
        for dname, (lx, ly) in labels.items():
            X, Y = pdf.T(lx, ly)
            pdf.text(X, Y, {"PRI": "PRIMARIO", "SEC": "SECONDARIO", "PE": "PE"}[dname], 5.0, "SansB",
                     (0.3, 0.2, 0.2), "center", 90 if dname == "PE" else 0)
        # quote delle barriere
        for (x1, y1, x2, y2, txt) in ((52, 36, 57, 36, "5.0"), (30, 44, 30, 49, "5.0"),
                                       (6.5, 30, 12, 30, "4+"), (6.5, 57, 6.5, 59.5, "2.5")):
            X1, Y1 = pdf.T(x1, y1)
            X2, Y2 = pdf.T(x2, y2)
            pdf.line(X1, Y1, X2, Y2, 0.4, (0.8, 0, 0))
            pdf.text((X1 + X2) / 2 + 1.5, (Y1 + Y2) / 2 + 1.0, txt + " mm", 2.4, "SansB", (0.8, 0, 0))
    layer_page(8, "Mappa di isolamento EN 50124-1",
               ("Zone di isolamento", ["#Tre domini elettrici",
                                       "Primario: batteria 24 VDC del veicolo, fusibile,",
                                       "protezioni, filtro EMI, hold-up, ingresso DC/DC.",
                                       "Secondario: uscita isolata del DC/DC e logica.",
                                       "PE: cassa, collegata solo al foro MH1.", None,
                                       "#Barriere (bianco)",
                                       "Nessun rame e nessuna via su tutti i 4 layer.",
                                       "Primario-secondario >= 5.0 mm",
                                       "Primario-PE >= 4.0 mm, secondario-PE >= 2.0 mm", None,
                                       "In Altium le barriere sono importate come",
                                       "aree di divieto (Keep-Out) su tutti i layer."],
                [(ZCOL["PRI"], "Primario", "box"), (ZCOL["SEC"], "Secondario", "box"),
                 (ZCOL["PE"], "PE (cassa)", "box")]), draw_iso)
    pdf.save()
