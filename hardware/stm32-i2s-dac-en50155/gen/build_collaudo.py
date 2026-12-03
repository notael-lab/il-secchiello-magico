"""Genera la procedura di collaudo HW-AUD-004 (PDF A4) con i disegni dei cablaggi di collaudo.
I limiti sono letti da collaudo/pc/limiti.json, gli stessi usati dal software di collaudo.
Uso:  python3 build_collaudo.py"""
import hashlib
import json
import os

from reportlab.graphics.shapes import Circle, Drawing, Line, Polygon, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

import design as D

for _n, _f in (("Sans", "DejaVuSans.ttf"), ("SansB", "DejaVuSans-Bold.ttf"), ("Mono", "DejaVuSansMono.ttf")):
    pdfmetrics.registerFont(TTFont(_n, f"/usr/share/fonts/truetype/dejavu/{_f}"))

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEST = os.path.join(ROOT, "collaudo")
LIM = json.load(open(os.path.join(TEST, "pc", "limiti.json")))
DOCNO, REV, DATE = "HW-AUD-004", "A (bozza)", "2026-12-03"
FW = os.path.join(TEST, "firmware", "build", "hwaud_testfw.elf")
FW_BIN = os.path.join(TEST, "firmware", "build", "hwaud_testfw.bin")

BODY = ParagraphStyle("body", fontName="Sans", fontSize=9, leading=12.2, spaceAfter=4)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.8, leading=9.6, spaceAfter=0)
SMALLB = ParagraphStyle("smallb", parent=SMALL, fontName="SansB")
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=12, bulletIndent=3, spaceAfter=2)
H1 = ParagraphStyle("h1", fontName="SansB", fontSize=13, leading=16, spaceBefore=8, spaceAfter=6,
                    textColor=colors.HexColor("#123c69"))
H2 = ParagraphStyle("h2", fontName="SansB", fontSize=10.5, leading=13, spaceBefore=6, spaceAfter=4)
TITLE = ParagraphStyle("t", fontName="SansB", fontSize=22, leading=28, alignment=TA_CENTER)
SUB = ParagraphStyle("s", fontName="Sans", fontSize=12, leading=16, alignment=TA_CENTER)
NOTE = ParagraphStyle("note", parent=BODY, fontSize=8.5, leading=11, backColor=colors.HexColor("#fff6e0"),
                      borderPadding=4, borderColor=colors.HexColor("#e0b040"), borderWidth=0.5, spaceBefore=4,
                      spaceAfter=8)
WARN = ParagraphStyle("warn", parent=NOTE, backColor=colors.HexColor("#fdecea"), borderColor=colors.HexColor("#c0392b"))


def P(t, st=BODY):
    return Paragraph(t, st)


def bullets(items):
    return [Paragraph(t, BUL, bulletText="•") for t in items]


def table(rows, widths, head=True, small=True, zebra=False):
    st = SMALL if small else BODY
    data = [[c if not isinstance(c, str) else Paragraph(c, SMALLB if (head and i == 0) else st) for c in r]
            for i, r in enumerate(rows)]
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1 if head else 0)
    style = [("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#999999")),
             ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 2),
             ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]
    if head:
        style.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dde6f0")))
    if zebra:
        for i in range(2 if head else 1, len(rows), 2):
            style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f6f6f6")))
    t.setStyle(TableStyle(style))
    return t


def f(v):
    if v is None:
        return "-"
    return (f"{v:g}" if isinstance(v, float) else str(v)).replace(".", ",")


def lim_rows(prefix_list):
    rows = [["Passo", "Prova / misura", "Min", "Max", "Unità"]]
    for k, v in LIM.items():
        if k.startswith("_") or not any(k.startswith(p) for p in prefix_list):
            continue
        rows.append([k, v["descr"], f(v["min"]), f(v["max"]), v["unita"]])
    return table(rows, [14, 112, 16, 16, 16], zebra=True)


# ====================================================================== disegni
def _box(d, x, y, w, h, label, sub=None, fill="#eef3f8", stroke="#123c69", fs=7.5):
    d.add(Rect(x, y, w, h, fillColor=colors.HexColor(fill), strokeColor=colors.HexColor(stroke), strokeWidth=0.8,
               rx=2, ry=2))
    d.add(String(x + w / 2, y + h / 2 + (2 if sub else -2.5), label, fontName="SansB", fontSize=fs,
                 textAnchor="middle"))
    if sub:
        for i, s in enumerate(sub.split("\n")):
            d.add(String(x + w / 2, y + h / 2 - 7 - 7.5 * i, s, fontName="Sans", fontSize=6.2, textAnchor="middle"))


def _arrow(d, x1, y1, x2, y2, col="#333333", w=0.9, label=None, both=False, dash=None):
    c = colors.HexColor(col)
    d.add(Line(x1, y1, x2, y2, strokeColor=c, strokeWidth=w, strokeDashArray=dash))
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    for (px, py, aa) in ([(x2, y2, a)] + ([(x1, y1, a + math.pi)] if both else [])):
        d.add(Polygon([px, py, px - 5 * math.cos(aa - 0.35), py - 5 * math.sin(aa - 0.35),
                       px - 5 * math.cos(aa + 0.35), py - 5 * math.sin(aa + 0.35)], fillColor=c, strokeColor=c))
    if label:
        d.add(String((x1 + x2) / 2 + 2, (y1 + y2) / 2 + 3, label, fontName="Sans", fontSize=6.2, fillColor=c))


def station_drawing():
    d = Drawing(170 * mm, 92 * mm)
    W = 170 * mm
    _box(d, 6, 150, 92, 44, "PC di collaudo", "collaudo.py\nverbali PDF / JSON")
    _box(d, 6, 70, 92, 40, "Alimentatore", "0-40 V, SCPI (LAN)")
    _box(d, 6, 10, 92, 40, "ST-LINK/V3", "SWD (solo stadio scheda)")
    _box(d, 160, 160, 82, 32, "Isolatore USB", ">= 2,5 kV")
    _box(d, 160, 100, 82, 40, "Scheda audio", "di misura, 24 bit\ningresso >= 10 kohm")
    _box(d, 300, 50, 120, 150, "DUT", "HW-AUD nel contenitore\n\nX1  24 VDC\nX2  LINE OUT\nX3  USB\nF1  terra",
         fill="#fff8e6", stroke="#b07000", fs=9)
    _box(d, 300, 5, 120, 30, "Tester di sicurezza", "IR / rigidità / continuità (area HV)",
         fill="#fdecea", stroke="#c0392b")
    _box(d, 160, 2, 82, 32, "Multimetro", "6 1/2 cifre")
    _arrow(d, 98, 175, 160, 175, label="USB")
    _arrow(d, 242, 175, 300, 175, label="TC-03 -> X3")
    _arrow(d, 300, 120, 242, 120, label="TC-02 <- X2")
    _arrow(d, 160, 112, 98, 162, label="USB")
    _arrow(d, 98, 90, 300, 90, label="TC-01 -> X1 (PE su F1)")
    _arrow(d, 52, 150, 52, 110, label="LAN", both=True)
    _arrow(d, 98, 45, 300, 60, label="TC-04 -> J2", dash=[3, 2])
    _arrow(d, 360, 35, 360, 50, col="#c0392b", label="ADP-PRI / ADP-SEC")
    d.add(String(W - 4, 2, "", fontName="Sans", fontSize=6))
    return d


def flow_drawing():
    steps = [("A", "Ispezione\nvisiva"), ("B", "Alimentazione\nscheda"), ("P", "Programmazione\nSWD"),
             ("F", "Funzionale\nscheda"), ("M", "Montaggio nel\ncontenitore"), ("I", "PE e\nisolamento"),
             ("F", "Funzionale\nfinale"), ("T", "Tenuta\nIP67"), ("Z", "Chiusura e\nregistrazione")]
    d = Drawing(170 * mm, 52 * mm)
    w, h, gap = 48, 40, 9.5
    for i, (k, s) in enumerate(steps):
        x = 4 + i * (w + gap)
        col = "#e8f2e8" if k in ("A", "B", "P", "F") and i < 4 else ("#f2f2f2" if k == "M" else "#eef3f8")
        _box(d, x, 90, w, h, k, s, fill=col)
        if i:
            _arrow(d, x - gap, 110, x, 110)
        _arrow(d, x + w / 2, 90, x + w / 2, 62, col="#c0392b", w=0.6)
    _box(d, 4, 20, 9 * (w + gap) - gap, 40, "Esito negativo: stop, etichetta rossa, rapporto di non conformità "
         "(cap. 9)", fill="#fdecea", stroke="#c0392b")
    d.add(String(4, 138, "Stadio SCHEDA (collaudo.py --stadio scheda)", fontName="SansB", fontSize=7,
                 fillColor=colors.HexColor("#2e7d32")))
    d.add(String(4 + 5 * (w + gap), 138, "Stadio FINALE (collaudo.py --stadio finale)", fontName="SansB",
                 fontSize=7, fillColor=colors.HexColor("#123c69")))
    return d


def _conn(d, x, y, title, pins, female, pitch=13):
    """Connettore come blocco con i pin numerati. Ritorna {pin: (x, y)} dei punti di uscita a destra."""
    h = pitch * len(pins) + 10
    d.add(Rect(x, y - h, 86, h, fillColor=colors.HexColor("#f4f4f4"), strokeColor=colors.black, strokeWidth=0.8))
    d.add(String(x + 43, y + 4, title, fontName="SansB", fontSize=7, textAnchor="middle"))
    pts = {}
    for i, (pn, name) in enumerate(pins):
        yy = y - 10 - i * pitch
        d.add(Circle(x + 10, yy + 2, 3.2, fillColor=colors.white if female else colors.black,
                     strokeColor=colors.black, strokeWidth=0.6))
        d.add(String(x + 17, yy, f"{pn}  {name}", fontName="Sans", fontSize=6.3))
        pts[pn] = (x + 86, yy + 2)
    return pts


def harness(title, left_title, left_pins, female, wires, right_title, note, height=60):
    """wires: [(pin, colore, etichetta a destra, colore_rgb)]"""
    d = Drawing(170 * mm, height * mm)
    top = height * mm - 14
    d.add(String(0, height * mm - 8, title, fontName="SansB", fontSize=8.5, fillColor=colors.HexColor("#123c69")))
    pts = _conn(d, 4, top - 6, left_title, left_pins, female)
    x_end = 330
    d.add(String(x_end + 50, top - 2, right_title, fontName="SansB", fontSize=7, textAnchor="middle"))
    for i, (pin, col, lab, rgb) in enumerate(wires):
        x0, y0 = pts[pin]
        y1 = top - 14 - i * 16
        c = colors.HexColor(rgb)
        d.add(Line(x0, y0, 160, y0, strokeColor=c, strokeWidth=1.6))
        d.add(Line(160, y0, 200, y1, strokeColor=c, strokeWidth=1.6))
        d.add(Line(200, y1, x_end, y1, strokeColor=c, strokeWidth=1.6))
        d.add(String(205, y1 + 3, col, fontName="Sans", fontSize=6))
        d.add(Rect(x_end, y1 - 5, 16, 10, fillColor=c, strokeColor=colors.black, strokeWidth=0.5))
        d.add(String(x_end + 20, y1 - 2.5, lab, fontName="Sans", fontSize=6.5))
    if note:
        for i, s in enumerate(note.split("\n")):
            d.add(String(4, 6 + 9 * (len(note.split("\n")) - 1 - i), s, fontName="Sans", fontSize=6.5,
                         fillColor=colors.HexColor("#444444")))
    return d


def harness_drawings():
    R, Y, K, BL, W_ = "#c0392b", "#c9a400", "#222222", "#2471a3", "#9e9e9e"
    out = []
    out.append(harness(
        "TC-01  Cavo di alimentazione di collaudo (X1) - 2 m", "M12 A 4p FEMMINA (lato cavo)",
        [(1, "+24 V"), (2, "n.c."), (3, "0 V"), (4, "PE")], True,
        [(1, "0,75 mm2 rosso, fusibile 1 A T in linea", "banana 4 mm rossa -> PSU +", R),
         (3, "0,75 mm2 nero", "banana 4 mm nera -> PSU -", K),
         (4, "1,5 mm2 giallo-verde", "occhiello M6 -> terra banco + F1", Y)],
        "Alimentatore e terra", "Connettore M12 cod. A 4 poli femmina da cablare (IP67), cavo FG16 / EN 50525.\n"
        "Il PE del banco va collegato al punto F1 del contenitore con il secondo ramo del cavo giallo-verde.", 62))
    out.append(harness(
        "TC-02  Cavo audio di collaudo (X2) - 1,5 m", "M12 A 5p MASCHIO (lato cavo)",
        [(1, "LINE L"), (2, "LINE R"), (3, "AGND"), (4, "n.c."), (5, "schermo")], False,
        [(1, "coppia 1 - bianco", "jack 6,3 TS 'L' punta -> ingresso 1", W_),
         (3, "coppia 1 - marrone + coppia 2 - marrone", "jack 'L' e 'R' manicotto", "#795548"),
         (2, "coppia 2 - bianco", "jack 6,3 TS 'R' punta -> ingresso 2", W_),
         (5, "calza", "ghiera M12 e jack (solo lato DUT)", "#888888")],
        "Scheda audio di misura", "Cavo 2 coppie twistate schermate 0,25 mm2. Calza collegata a 360 gradi sul "
        "connettore M12 e lasciata\nscollegata sul lato jack per evitare anelli di massa con il PC.", 66))
    out.append(harness(
        "TC-04  Cavo di programmazione SWD (J2, solo stadio scheda)", "J2 Cortex Debug 10p 1,27",
        [(1, "VTREF +3V3"), (2, "SWDIO"), (3, "GND"), (4, "SWCLK"), (5, "GND"), (6, "SWO"), (9, "GNDDET"),
         (10, "NRST")], True,
        [(1, "piattina 10 poli 1,27 mm", "ST-LINK/V3 pin T_VCC", R), (2, "", "T_SWDIO", BL),
         (4, "", "T_SWCLK", BL), (10, "", "T_NRST", BL), (3, "", "GND", K)],
        "ST-LINK/V3 (STDC14 -> 10p)", "Usare l'adattatore STDC14 / 10 poli fornito con lo ST-LINK/V3. Pin 1 "
        "(segno rosso) verso il lato di J2 marcato '1'.\nLa scheda va alimentata da J1 durante la programmazione "
        "(VTREF è solo un riferimento).", 84))
    out.append(harness(
        "ADP-PRI  Adattatore per prove di isolamento - lato primario (X1)", "M12 A 4p FEMMINA",
        [(1, "+24 V"), (2, "n.c."), (3, "0 V"), (4, "PE")], True,
        [(1, "ponticello 1-3 interno", "cavo HV silicone 5 kV -> morsetto HV", R),
         (3, "", "(ponticellato con 1)", R)],
        "Tester di sicurezza", "Il pin 4 (PE) NON è collegato: il PE viene portato al ritorno tramite F1. "
        "Marcare l'adattatore 'ALTA TENSIONE'.", 56))
    out.append(harness(
        "ADP-SEC  Adattatore per prove di isolamento - lato secondario (X2, X3, F1)", "M12 A 5p MASCHIO + USB-B",
        [(1, "X2 L"), (2, "X2 R"), (3, "X2 AGND"), (5, "X2 schermo"), ("U", "USB-B (tutti)")], False,
        [(1, "tutti i pin ponticellati", "cavo nero -> ritorno (RETURN)", K),
         ("U", "", "(stesso nodo)", K), (5, "", "pinza a coccodrillo -> punto F1", K)],
        "Ritorno del tester", "Mette in comune secondario (SEC) e PE: la prova PRI -> (SEC + PE) verifica "
        "contemporaneamente\nl'isolamento rinforzato del DC/DC e quello di base verso l'involucro.", 70))
    return out


# ====================================================================== testo
def fw_info():
    if os.path.exists(FW_BIN):
        h = hashlib.sha256(open(FW_BIN, "rb").read()).hexdigest()
        return os.path.getsize(FW_BIN), h
    return 0, "-"


def build(path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=20 * mm, rightMargin=18 * mm, topMargin=20 * mm,
                            bottomMargin=18 * mm, title=f"{DOCNO} Procedura di collaudo", author="Generato con Claude Code",
                            subject="Procedura di collaudo HW-AUD")

    def deco(c, d):
        c.saveState()
        c.setFont("Sans", 7.5)
        c.setFillColor(colors.HexColor("#555555"))
        c.drawString(20 * mm, A4[1] - 12 * mm, f"{DOCNO}  rev. {REV}  -  Procedura di collaudo HW-AUD")
        c.drawRightString(A4[0] - 18 * mm, A4[1] - 12 * mm, D.PROJECT)
        c.line(20 * mm, A4[1] - 13.5 * mm, A4[0] - 18 * mm, A4[1] - 13.5 * mm)
        c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"pagina {d.page}")
        c.drawString(20 * mm, 10 * mm, f"{DATE}  -  documento generato dal modello di progetto")
        c.restoreState()

    p = LIM["_parametri"]
    size, sha = fw_info()
    s = []
    # ---------------------------------------------------------------- copertina
    s += [Spacer(1, 40 * mm), P("PROCEDURA DI COLLAUDO", TITLE), Spacer(1, 4 * mm),
          P("Scheda audio I2S HW-AUD in contenitore IP67<br/>prove di serie: programmazione, isolamento, prova "
            "funzionale", SUB), Spacer(1, 14 * mm)]
    s.append(table([["Documento", DOCNO], ["Revisione", REV], ["Data", DATE],
                    ["Prodotto", "HW-AUD: scheda HW-AUD-001/002 nel contenitore HW-AUD-003"],
                    ["Firmware di collaudo", f"HW-AUD-TESTFW 1.0 ({size} byte)"],
                    ["SHA-256 firmware (.bin)", f"<font name='Mono' size='6.5'>{sha}</font>"],
                    ["Software di collaudo", "collaudo/pc/collaudo.py 1.0"]], [50, 110], head=False, small=False))
    s += [Spacer(1, 10 * mm), table([["Redatto", "Verificato", "Approvato"], ["\n\n", "\n\n", "\n\n"]],
                                    [53, 53, 54], small=False)]
    s.append(PageBreak())
    # ---------------------------------------------------------------- indice
    s += [P("Indice", H1)]
    for t in ["1. Scopo e campo di applicazione", "2. Documenti di riferimento", "3. Sicurezza",
              "4. Strumentazione", "5. Cablaggi e adattatori di collaudo", "6. Stazione e sequenza di collaudo",
              "7. Descrizione delle fasi", "8. Firmware e software di collaudo",
              "9. Non conformità e ripetizione delle prove", "10. Registrazioni",
              "Allegato A - Disegni dei cablaggi di collaudo", "Allegato B - Modulo di registrazione manuale"]:
        s.append(P(t))
    # ---------------------------------------------------------------- 1
    s += [P("1. Scopo e campo di applicazione", H1),
          P("La procedura definisce le prove di serie (routine test, EN 50155) che ogni esemplare dell'apparecchio "
            "HW-AUD deve superare prima della consegna: programmazione, verifiche elettriche della scheda, continuità "
            "di protezione, prove di isolamento, prova funzionale completa e prova di tenuta del contenitore IP67."),
          P("Il collaudo è diviso in due stadi, eseguiti dallo stesso software:"),
          *bullets(["<b>Stadio scheda</b> (fasi A, B, P, F): scheda nuda, prima del montaggio nel contenitore. Il "
                    "connettore SWD J2 è accessibile solo in questo stadio.",
                    "<b>Stadio finale</b> (fasi I, F, T, Z): apparecchio chiuso, collegato solo tramite i connettori "
                    "a pannello X1, X2, X3 e il punto di terra F1."]),
          P("Sono escluse le prove di tipo (temperatura, vibrazioni EN 61373, EMC EN 50121-3-2, interruzioni di "
            "alimentazione classe S2, IP67 completa EN 60529), che si eseguono sul prototipo con un piano di "
            "qualifica dedicato."),
          P("2. Documenti di riferimento", H1),
          table([["Documento", "Titolo / uso"],
                 ["HW-AUD-001", "Schema elettrico e distinta materiali"],
                 ["HW-AUD-002", "Layout PCB (punti di prova TP1-TP6, connettore SWD J2)"],
                 ["HW-AUD-003", "Tavole meccaniche del contenitore IP67 (foglio 7: prove proposte)"],
                 ["EN 50155", "Applicazioni ferroviarie - Apparecchiature elettroniche: prove di serie"],
                 ["EN 50124-1", "Coordinamento dell'isolamento"],
                 ["EN 60529", "Gradi di protezione degli involucri (IP)"],
                 ["EN 50191", "Installazione e uso delle apparecchiature di prova elettriche (aree di prova HV)"],
                 ["EN 61340-5-1", "Protezione dei dispositivi elettronici dalle scariche elettrostatiche"],
                 ["IPC-A-610 cl. 3", "Criteri di accettabilità degli assiemi elettronici"],
                 ["CEI 11-27", "Lavori su impianti elettrici: qualifica del personale (PES / PAV)"]], [32, 128]),
          P("3. Sicurezza", H1),
          P(f"<b>ALTA TENSIONE.</b> La fase I usa tensioni fino a {p['hipot_vrms']} Vrms e {p['ir_vdc']} VDC. Le "
            "prove si eseguono in un'area di prova conforme a EN 50191, con protezione interbloccata, pulsante di "
            "emergenza e segnalazione luminosa, da personale qualificato (PES/PAV). Al termine scaricare "
            "l'apparecchio con il tester prima di toccare i connettori.", WARN),
          *bullets(["Tutte le fasi con la scheda nuda si eseguono su postazione ESD (EN 61340-5-1): braccialetto, "
                    "piano dissipativo, contenitori conduttivi.",
                    "L'alimentatore deve avere il limite di corrente impostato prima di accendere l'uscita (valori "
                    "nelle fasi B e F).",
                    "Il PC si collega all'apparecchio solo tramite l'isolatore USB: durante le prove l'apparecchio è "
                    "riferito al PE del banco attraverso R1/C9."]),
          ]
    # ---------------------------------------------------------------- 4
    s += [P("4. Strumentazione", H1),
          P("Tutti gli strumenti devono essere in corso di taratura (ISO 9001 par. 7.1.5). Il numero di "
            "identificazione degli strumenti usati va riportato nel registro della stazione."),
          table([["Strumento", "Requisiti minimi", "Uso"],
                 ["Alimentatore programmabile", "0-40 V / 1 A, lettura corrente risoluzione 0,1 mA, interfaccia "
                  "SCPI (LAN o USB)", "B, F"],
                 ["Multimetro digitale", "6 1/2 cifre, 0,01 % in DCV, portata 10 Mohm", "B, I02"],
                 ["Tester di sicurezza", f"IR {p['ir_vdc']} VDC fino a >= 2 Gohm; rigidità AC 0-1500 Vrms 50 Hz, "
                  "misura corrente 0,01 mA, soglia e rampa programmabili; continuità 4 fili >= 10 A", "I"],
                 ["Scheda audio di misura", "24 bit / 48 kHz, ingresso linea >= 10 kohm, fondo scala >= 2,5 Vrms, "
                  "rumore <= -100 dBV, THD+N <= -90 dB; calibrata con riferimento 1 kHz 1 Vrms", "F"],
                 ["ST-LINK/V3 (o V2)", "con adattatore 10 poli passo 1,27 mm", "P, Z"],
                 ["Isolatore USB 2.0", "full speed, isolamento >= 2,5 kV", "F"],
                 ["Tester di tenuta", "decadimento di pressione, 0-50 kPa, risoluzione 0,01 kPa", "T"],
                 ["PC di collaudo", "Windows 10/11 o Linux, Python >= 3.10, OpenOCD >= 0.12 o "
                  "STM32CubeProgrammer", "tutte"]], [40, 104, 16]),
          ]
    # ---------------------------------------------------------------- 5
    s += [P("5. Cablaggi e adattatori di collaudo", H1),
          P("I disegni sono nell'Allegato A. I cablaggi sono parte della stazione: vanno identificati con "
            "etichetta e controllati (continuità e isolamento) ogni 6 mesi o dopo una riparazione."),
          table([["Codice", "Descrizione", "Stadio"],
                 ["TC-01", "Cavo di alimentazione: M12 A 4p femmina -> banane PSU, fusibile 1 A T, PE su F1", "finale"],
                 ["TC-02", "Cavo audio: M12 A 5p maschio schermato -> 2 jack 6,3 mm (L, R) verso la scheda audio",
                  "finale"],
                 ["TC-03", "Cavo USB A-B 1,8 m + isolatore USB", "entrambi"],
                 ["TC-04", "Piattina SWD 10 poli 1,27 mm per ST-LINK", "scheda"],
                 ["TC-07", "Cavo di alimentazione scheda: puntali per morsetto J1 (5,08 mm) -> banane PSU, "
                  "fusibile 1 A T", "scheda"],
                 ["TC-08", "Cavo audio scheda: puntali per morsetto J3 (3,81 mm: 1 L, 2 AGND, 3 R) -> 2 jack 6,3 mm",
                  "scheda"],
                 ["ADP-PRI", "Adattatore HV: M12 4p femmina con pin 1 e 3 ponticellati -> morsetto HV", "finale"],
                 ["ADP-SEC", "Adattatore ritorno: M12 5p maschio e spina USB-B con tutti i pin ponticellati + pinza "
                  "su F1 -> RETURN", "finale"],
                 ["ADP-PRESS", "Raccordo M12x1,5 con O-ring e portagomma 6 mm, al posto della valvola, per la prova "
                  "di tenuta", "finale"],
                 ["TAP-M12", "Tappi di protezione M12 (pos. 19 del disegno HW-AUD-003) per X1, X2 durante la "
                  "prova di tenuta", "finale"]], [20, 124, 16]),
          ]
    # ---------------------------------------------------------------- 6
    s += [PageBreak(), P("6. Stazione e sequenza di collaudo", H1), station_drawing(),
          P("Figura 1 - Stazione di collaudo (stadio finale). Nello stadio scheda la scheda è collegata con TC-07, "
            "TC-08, TC-03 su J4 e TC-04 su J2.", SMALL), Spacer(1, 4 * mm), flow_drawing(),
          P("Figura 2 - Sequenza delle fasi. Ogni fase si interrompe al primo passo fuori limite.", SMALL),
          Spacer(1, 3 * mm),
          table([["Fase", "Contenuto", "Durata stimata"],
                 ["A", "Ispezione visiva IPC-A-610 classe 3", "3 min"],
                 ["B", "Resistenze delle alimentazioni, accensione a 24 V con limite di corrente, tensioni ai TP", "4 min"],
                 ["P", "Programmazione e verifica del firmware di collaudo via SWD", "1 min"],
                 ["F", "Prova funzionale automatica (USB, autotest, LED, audio, watchdog, 0,7 / 1,25 Un)", "3 min"],
                 ["M", "Montaggio nel contenitore (sequenza del disegno HW-AUD-003 foglio 3)", "15 min"],
                 ["I", "Continuità PE, resistenza di isolamento, rigidità dielettrica, isolamento dopo la prova", "6 min"],
                 ["F", "Prova funzionale ripetuta tramite i connettori a pannello", "3 min"],
                 ["T", "Prova di tenuta a decadimento di pressione", "3 min"],
                 ["Z", "Registrazione dei dati di collaudo nella flash, firmware applicativo", "1 min"]],
                [14, 124, 22])]
    # ---------------------------------------------------------------- 7
    s += [PageBreak(), P("7. Descrizione delle fasi", H1),
          P("Il software di collaudo guida l'operatore passo per passo, applica i limiti di <i>limiti.json</i> e "
            "registra ogni misura. Le tabelle di questo capitolo sono generate dallo stesso file. Se il software "
            "non è disponibile la procedura si esegue a mano con il modulo dell'Allegato B."),
          P("7.1 Fase A - Ispezione visiva", H2),
          *bullets(["A01 assenza di danni, saldature conformi, nessun corto visibile;",
                    "A02 polarità di C5, C6, D1, D2, D3, LED e orientamento dei circuiti integrati;",
                    "A03 condensatori Y2 C1, C2, C9 e resistore R1 montati, barriere di isolamento pulite (nessun "
                    "residuo di flussante o di saldatura nelle fasce senza rame);",
                    "A04 etichetta con il numero di serie applicata."]),
          P("7.2 Fase B - Scheda non programmata", H2),
          P("Con l'alimentatore spento si misurano le resistenze tra i punti di prova e TP4 (GND) per escludere "
            "cortocircuiti sulle alimentazioni. Poi si alimenta da J1 con il cavo TC-07 a 24,0 V con limite di "
            "corrente di 150 mA: l'assorbimento iniziale carica C5/C6 (2 x 220 uF) e può raggiungere "
            "brevemente il limite. Dopo 2 s si leggono corrente e tensioni."),
          lim_rows(["B"]),
          P("7.3 Fase P - Programmazione", H2),
          P("Con la scheda alimentata si collega lo ST-LINK a J2 (TC-04). Il software esegue "
            "<font name='Mono'>openocd ... program hwaud_testfw.elf verify reset</font>: vengono cancellati solo i "
            "settori usati dall'immagine, la pagina dei dati di collaudo (0x0803F800) resta intatta. Il passo è "
            "superato se la verifica di lettura è corretta. Lo SHA-256 dell'immagine è riportato nel verbale."),
          P("7.4 Fase F - Prova funzionale", H2),
          P("Il PC comunica con il firmware di collaudo tramite la porta seriale virtuale USB (VID:PID 0483:5740). "
            "I passi sono automatici, tranne la conferma visiva dei LED. Il livello audio atteso a -6 dBFS è "
            "2,1 Vrms x 0,5 = 1,05 Vrms, ridotto dal partitore R36/R37 (470 ohm) con l'ingresso della scheda audio: "
            "il limite si applica allo scarto dal valore atteso. Frequenze di prova: 1 kHz (L), 1,5 kHz (R), 125 Hz "
            "e 10 kHz; la frequenza di campionamento del DAC è 46 875 Hz (72 MHz / 1536)."),
          lim_rows(["F"]),
          P("F03: il firmware deve riportare flash 256 KB, quarzo HSE funzionante e SYSCLK 72 MHz (in caso di "
            "guasto del quarzo il firmware funziona a 48 MHz da HSI, per poter comunicare, e il passo fallisce). "
            "F04: autotest interno (HSE, VDDA, 5 V, RAM, temperatura, flash). F07: comando di un LED alla volta "
            "e conferma dell'operatore. F13: il watchdog indipendente deve resettare l'MCU entro 100 ms e la "
            "scheda deve riapparire sulla USB. F14/F15: funzionamento ai limiti continui di EN 50155 (0,7 Un = "
            "16,8 V e 1,25 Un = 30 V), con autotest superato.", SMALL),
          P("7.5 Fase I - Continuità di protezione e isolamento", H2),
          P("Apparecchio chiuso, spento, scollegato. La prova si esegue tra il primario (X1 pin 1 + 3 "
            "ponticellati) e l'insieme di secondario e PE (X2, X3 e il punto F1 collegati al ritorno). In "
            "questa configurazione si sollecitano insieme l'isolamento rinforzato del convertitore U1 (barriera "
            "PRI-SEC da 5 mm) e l'isolamento verso l'involucro (PRI-PE)."),
          table([["Passo", "Configurazione", "Parametri"],
                 ["I01", "Milliohmmetro 4 fili tra F1 e: coperchio, X1 pin 4, ghiera X2, distanziale MH1 (prima "
                  "della chiusura)", "corrente >= 10 A, limite 0,1 ohm"],
                 ["I02", "Multimetro tra X2 pin 3 (AGND) e F1: verifica di R1 (1 Mohm, massa logica -> PE)",
                  "0,95-1,05 Mohm"],
                 ["I03", "ADP-PRI su X1 -> HV; ADP-SEC su X2, X3 + F1 -> RETURN",
                  f"{p['ir_vdc']} VDC, lettura a {p['ir_s']} s"],
                 ["I04", "come I03", f"{p['hipot_vrms']} Vrms 50 Hz, rampa {p['hipot_rampa_s']} s, "
                  f"{p['hipot_s']} s, soglia {p['hipot_trip_ma']:g} mA"],
                 ["I05", "come I03", f"{p['ir_vdc']} VDC, dopo la prova dielettrica"]], [14, 106, 40]),
          P("La corrente attesa nella prova dielettrica è capacitiva: C1 + C2 (2 x 4,7 nF verso PE) più la "
            "capacità di isolamento di U1, circa 10 nF in totale, cioè 2 pi x 50 Hz x 10 nF x 500 V = circa 1,6 mA. "
            "Valori molto più bassi indicano un collegamento mancante dell'adattatore, valori più alti un "
            "difetto. L'isolamento SEC-PE non è sollecitato con alta tensione perché è chiuso da R1 per progetto: "
            "la sua integrità si verifica con I02.", SMALL),
          lim_rows(["I"]),
          P(f"{p['_nota_isolamento']}", NOTE),
          P("7.6 Fase T - Tenuta del contenitore", H2),
          P("Prova di produzione del grado IP67 per decadimento di pressione: si sostituisce la valvola di "
            "compensazione con ADP-PRESS, si chiudono X1 e X2 con i tappi e X3 con il suo tappo a vite, si "
            "pressurizza a 20 kPa, si attendono 30 s di stabilizzazione e si misura la caduta in 60 s. Al termine "
            "si rimonta la valvola. La correlazione con la prova di immersione EN 60529 (IPX7) va stabilita "
            "sui campioni di qualifica."),
          lim_rows(["T"]),
          P("7.7 Fase Z - Chiusura", H2),
          P("Il software scrive nella pagina flash 0x0803F800 il record <font name='Mono'>SN=...;D=AAAAMMGG;"
            "ESITO=OK;PROC=HW-AUD-004A</font> e lo rilegge. Quando sarà disponibile il firmware applicativo, il "
            "software lo programma (opzione <font name='Mono'>firmware_applicativo</font> nella configurazione "
            "della stazione) senza cancellare la pagina dei dati e, con <font name='Mono'>--rdp</font>, attiva la "
            "protezione in lettura RDP livello 1. Il firmware applicativo deve lasciare libera l'ultima pagina da "
            "2 KB della flash."),
          ]
    # ---------------------------------------------------------------- 8
    s += [P("8. Firmware e software di collaudo", H1),
          P("8.1 Firmware di collaudo (collaudo/firmware)", H2),
          P("Firmware bare-metal per STM32F103RCT6, senza librerie esterne. Implementa: porta seriale virtuale "
            "USB CDC in polling, uscita I2S2 con MCLK verso il PCM5102A (DMA circolare), misure ADC (5 V tramite "
            "R4/R5, VDDA tramite VREFINT, temperatura), comando LED e mute, prova del watchdog, record di "
            "collaudo in flash. Si compila con <font name='Mono'>make</font> (arm-none-eabi-gcc). Con "
            "<font name='Mono'>make sim</font> lo stesso interprete dei comandi si compila per PC ed è usato dal "
            "software in modalità simulazione. <font name='Mono'>make test</font> verifica il generatore di toni."),
          table([["Comando", "Risposta / effetto"],
                 ["ID?", "OK HW-AUD-TESTFW 1.0 UID=... FLASH=256 SYSCLK=72000000 HSE=1 FS=46875"],
                 ["RST?", "causa dell'ultimo reset: PIN, POR, SW, IWDG, WWDG, LPWR"],
                 ["MEAS?", "OK V5=&lt;mV&gt; VDDA=&lt;mV&gt; TEMP=&lt;decimi di grado C&gt;"],
                 ["VBUS?", "stato del rilevamento VBUS (PC9)"],
                 ["LED &lt;RUN|ERR|AUDIO|USB|ALL&gt; &lt;0|1&gt;", "comando manuale dei LED; LED AUTO ripristina le "
                  "segnalazioni automatiche"],
                 ["TONE &lt;fL&gt; &lt;fR&gt; &lt;dBFS&gt;", "sinusoidi sui due canali, frequenze multiple di 125 Hz (0 = silenzio), "
                  "livello 0...-100 dBFS"],
                 ["TONE? / STOP / MUTE &lt;0|1&gt;", "stato del generatore / silenzio / XSMT del DAC"],
                 ["SELFTEST", "OK HSE=... VDDA=... V5=... RAM=... TEMP=... FLASH=... RESULT=PASS|FAIL"],
                 ["NV &lt;testo&gt; / NV?", "scrive / legge il record di collaudo (max 63 caratteri)"],
                 ["WDTEST / RESET", "reset tramite watchdog indipendente (~100 ms) / reset software"]], [52, 108]),
          P("Il VID:PID 0483:5740 è quello del CDC di esempio di STMicroelectronics: è accettabile solo per il "
            "collaudo interno. Il prodotto deve usare codici USB propri.", NOTE),
          P("8.2 Software PC (collaudo/pc)", H2),
          *bullets(["Installazione: <font name='Mono'>pip install -r requirements.txt</font>; OpenOCD o "
                    "STM32CubeProgrammer nel PATH.",
                    "Configurazione della stazione: copiare <font name='Mono'>stazione_esempio.json</font> e "
                    "impostare indirizzo dell'alimentatore, dispositivo e taratura della scheda audio "
                    "(<font name='Mono'>vrms_fs</font>: tensione efficace che dà il fondo scala), resistenza di "
                    "ingresso, programmatore. Se l'alimentatore non è SCPI usare <font name='Mono'>\"tipo\": "
                    "\"manuale\"</font>: il software chiede all'operatore di impostarlo e di leggere la corrente.",
                    "Stadio scheda: <font name='Mono'>python3 collaudo.py --sn &lt;SN&gt; --operatore &lt;nome&gt; "
                    "--stadio scheda --stazione banco1.json</font>",
                    "Stadio finale: come sopra con <font name='Mono'>--stadio finale</font>.",
                    "Simulazione (formazione e verifica del software, nessuno strumento): "
                    "<font name='Mono'>--sim --auto</font>. Il verbale è marcato SIMULAZIONE.",
                    "Uscita: <font name='Mono'>verbali/&lt;SN&gt;_&lt;stadio&gt;_&lt;data&gt;.pdf</font> e "
                    "<font name='Mono'>.json</font>. Il codice di uscita è 0 solo se il collaudo è superato."]),
          ]
    # ---------------------------------------------------------------- 9, 10
    s += [P("9. Non conformità e ripetizione delle prove", H1),
          *bullets(["Al primo passo fuori limite il software interrompe la fase. L'apparecchio riceve "
                    "un'etichetta rossa e viene aperto un rapporto di non conformità con il verbale allegato.",
                    "Dopo una riparazione si ripete lo stadio interessato dall'inizio. Una riparazione sul primario "
                    "o sulle barriere di isolamento richiede sempre la ripetizione della fase I.",
                    "La prova dielettrica si ripete al massimo una volta sullo stesso esemplare, a una tensione non "
                    "superiore all'80 % di quella di prova, salvo diversa indicazione della specifica del cliente.",
                    "Un guasto ripetuto sullo stesso passo su più esemplari (3 su un lotto) va segnalato "
                    "all'ingegneria: può indicare un difetto di progetto, di processo o del banco.",
                    "Con alimentatore o scheda audio non idonei (autotest della stazione fallito) il collaudo non "
                    "è valido e va ripetuto."]),
          P("10. Registrazioni", H1),
          *bullets(["Verbale PDF firmato dall'operatore e JSON con tutte le misure, archiviati per numero di serie "
                    "per tutta la vita del prodotto.",
                    "Record nella flash dell'apparecchio (SN, data, esito, procedura), leggibile con il comando NV?.",
                    "Registro della stazione: identificativi e scadenze di taratura degli strumenti, verifiche "
                    "periodiche dei cablaggi.",
                    "Statistiche: le correnti e i livelli audio dei primi 10 esemplari servono a riesaminare i "
                    "limiti (media +/- 4 sigma, comunque entro i limiti di progetto)."]),
          ]
    # ---------------------------------------------------------------- allegati
    s += [PageBreak(), P("Allegato A - Disegni dei cablaggi di collaudo", H1)]
    for dr in harness_drawings():
        s += [KeepTogether([dr, Spacer(1, 5 * mm)])]
    s += [P("TC-03: cavo USB 2.0 A-B schermato 1,8 m inserito dopo un isolatore USB full speed. TC-07 e TC-08: "
            "puntali isolati da 0,75 mm2 (alimentazione) e 0,25 mm2 schermati (audio) con le stesse terminazioni "
            "lato strumento di TC-01 e TC-02. ADP-PRESS: raccordo M12x1,5 in ottone nichelato, O-ring NBR, "
            "portagomma 6 mm verso il tester di tenuta.", SMALL)]
    # ---------------------------------------------------------------- allegato B
    s += [PageBreak(), P("Allegato B - Modulo di registrazione manuale", H1),
          P("Da usare solo se il software di collaudo non è disponibile. Numero di serie: ______________  "
            "Operatore: ______________  Data: __________  Stazione: __________"),
          ]
    rows = [["Passo", "Prova / misura", "Limiti", "Valore", "OK/NO"]]
    manual = [("A01-A04", "Ispezione visiva (cap. 7.1)", "-")]
    for k, v in LIM.items():
        if k.startswith("_"):
            continue
        lo, hi = v["min"], v["max"]
        lims = (f"{f(lo)} ... {f(hi)}" if lo is not None and hi is not None
                else (f">= {f(lo)}" if lo is not None else f"<= {f(hi)}")) + f" {v['unita']}"
        manual.append((k, v["descr"], lims))
        if k == "B07":
            manual.append(("P01", "Programmazione e verifica del firmware di collaudo", "verifica OK"))
        if k == "F06":
            manual.append(("F07", "LED RUN / ERR / AUDIO / USB comandati uno alla volta", "conferma visiva"))
    manual.append(("Z01", "Record di collaudo scritto e riletto (NV?)", "uguale"))
    for r in manual:
        rows.append([r[0], r[1], r[2], "", ""])
    s.append(table(rows, [16, 84, 34, 18, 12], zebra=True))
    s += [Spacer(1, 8 * mm), table([["Esito finale", "Firma operatore", "Firma controllo qualità"],
                                    ["SUPERATO / NON SUPERATO\n\n", "\n\n", "\n\n"]], [53, 53, 54], small=False)]
    doc.build(s, onFirstPage=lambda c, d: None, onLaterPages=deco)


if __name__ == "__main__":
    out = os.path.join(ROOT, "STM32_I2S_DAC_EN50155_COLLAUDO.pdf")
    build(out)
    print(out)
