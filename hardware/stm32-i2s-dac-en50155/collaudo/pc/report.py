"""Verbale di collaudo: JSON (archivio, tracciabilità) e PDF (firma)."""
import json

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

try:
    pdfmetrics.registerFont(TTFont("Sans", "DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("SansB", "DejaVuSans-Bold.ttf"))
    F, FB = "Sans", "SansB"
except Exception:          # font DejaVu non disponibili: Helvetica
    F, FB = "Helvetica", "Helvetica-Bold"

ST = ParagraphStyle("n", fontName=F, fontSize=8, leading=10)
STB = ParagraphStyle("b", fontName=FB, fontSize=8, leading=10)
STH = ParagraphStyle("h", fontName=FB, fontSize=14, leading=18)


def fmt(v):
    if v is None:
        return ""
    if isinstance(v, float):
        if abs(v) < 5e-4:
            v = 0.0
        return f"{v:.4g}".replace(".", ",")
    return str(v)


def save_json(data, path):
    with open(path, "w") as fh:
        json.dump(data, fh, indent=1, ensure_ascii=False)


def save_pdf(data, path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=14 * mm,
                            bottomMargin=14 * mm, title=f"Verbale di collaudo {data['sn']}",
                            author="Software di collaudo HW-AUD")
    h = data
    esito = "SUPERATO" if h["esito"] else "NON SUPERATO"
    hexcol = "#1b7f3b" if h["esito"] else "#b3261e"
    col = colors.HexColor(hexcol)
    story = [Paragraph("VERBALE DI COLLAUDO - SCHEDA AUDIO HW-AUD (EN 50155)", STH), Spacer(1, 3 * mm)]
    info = [
        ["Numero di serie", h["sn"], "Procedura", h["procedura"]],
        ["Stadio / fasi", f"{h['stadio']}  ({','.join(h['fasi'])})", "Data e ora", h["inizio"]],
        ["UID MCU", h.get("uid", "-"), "Operatore", h["operatore"]],
        ["Firmware collaudo", h.get("fw", "-"), "Stazione", h["stazione"]],
        ["SHA-256 immagine", (h.get("fw_sha256") or "-")[:32], "Software PC", h["sw"]],
        ["Alimentatore", h.get("psu", "-"), "Modalità", "SIMULAZIONE" if h["sim"] else "reale"],
    ]
    t = Table([[Paragraph(str(c), STB if i % 2 == 0 else ST) for i, c in enumerate(r)] for r in info],
              colWidths=[32 * mm, 58 * mm, 26 * mm, 64 * mm])
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
                           ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#eeeeee")),
                           ("BACKGROUND", (2, 0), (2, -1), colors.HexColor("#eeeeee")),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story += [t, Spacer(1, 4 * mm)]
    rows = [[Paragraph(x, STB) for x in ("Passo", "Descrizione", "Misura", "Min", "Max", "Unità", "Esito")]]
    style = [("GRID", (0, 0), (-1, -1), 0.3, colors.grey), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dddddd")),
             ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]
    for i, r in enumerate(h["risultati"], 1):
        ok = r["esito"]
        rows.append([Paragraph(r["id"], ST), Paragraph(r["descr"] + (f" <i>({r['nota']})</i>" if r.get("nota") else ""), ST),
                     Paragraph(fmt(r.get("valore")), ST), Paragraph(fmt(r.get("min")), ST),
                     Paragraph(fmt(r.get("max")), ST), Paragraph(r.get("unita") or "", ST),
                     Paragraph("OK" if ok else "NO", STB)])
        style.append(("TEXTCOLOR", (6, i), (6, i), colors.HexColor("#1b7f3b") if ok else colors.HexColor("#b3261e")))
        if not ok:
            style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#fbe9e7")))
    t = Table(rows, colWidths=[15 * mm, 80 * mm, 22 * mm, 15 * mm, 15 * mm, 14 * mm, 13 * mm], repeatRows=1)
    t.setStyle(TableStyle(style))
    story += [t, Spacer(1, 5 * mm)]
    v = Table([[Paragraph("ESITO", STB), Paragraph(f"<font color='{hexcol}'><b>{esito}</b></font>", STH)]], colWidths=[32 * mm, 148 * mm])
    v.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, col), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story += [v, Spacer(1, 8 * mm)]
    s = Table([["Operatore di collaudo", "Controllo qualità"], ["\n\nfirma ____________________", "\n\nfirma ____________________"]],
              colWidths=[90 * mm, 90 * mm])
    s.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, -1), F), ("FONTSIZE", (0, 0), (-1, -1), 8),
                           ("BOX", (0, 0), (0, -1), 0.3, colors.grey), ("BOX", (1, 0), (1, -1), 0.3, colors.grey)]))
    story.append(s)
    if h["sim"]:
        story += [Spacer(1, 4 * mm), Paragraph("Verbale generato in modalità simulazione: dati non validi per la "
                                               "consegna del prodotto.", STB)]
    doc.build(story)
