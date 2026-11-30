"""Anteprima PDF (A3 orizzontale) generata dallo stesso modello dati del file EAGLE."""
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from model import rot_xy, G
from eagle import net_segments, text_positions

pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("SansB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Mono", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"))

W, H = 420.0, 297.0
POWER_NETS = {"GND", "+3V3", "+3V3A", "+5V", "+5V_A", "VDDA", "PE", "VIN_FILT", "VIN_RTN"}
C_SYM = (0.55, 0.0, 0.0)
C_BODY = (1.0, 1.0, 0.86)
C_WIRE = (0.0, 0.45, 0.0)
C_LABEL = (0.0, 0.0, 0.55)
C_PWR = (0.75, 0.0, 0.0)
C_TXT = (0.1, 0.1, 0.1)
C_FRAME = (0.45, 0.45, 0.45)
C_NOTE = (0.25, 0.25, 0.55)


class Pdf:
    def __init__(self, path, meta):
        self.c = canvas.Canvas(path, pagesize=landscape(A3))
        self.c.setTitle(meta["title"])
        self.c.setAuthor("Generato con Claude Code")
        self.c.setSubject(meta["subject"])
        self.meta = meta

    # ------------------------------------------------------------ primitive
    def text(self, x, y, s, size=1.778, font="Sans", color=C_TXT, align="left", angle=0):
        c = self.c
        c.saveState()
        c.setFillColorRGB(*color)
        c.setFont(font, size * 1.25)  # altezza maiuscole ~ size (come EAGLE)
        c.translate(x, y)
        if angle:
            c.rotate(angle)
        w = pdfmetrics.stringWidth(s, font, size * 1.25)
        dx = {"left": 0, "center": -w / 2, "right": -w}[align]
        c.drawString(dx, 0, s)
        c.restoreState()
        return w

    def line(self, x1, y1, x2, y2, w=0.254, color=C_SYM, dash=None):
        c = self.c
        c.setStrokeColorRGB(*color)
        c.setLineWidth(max(w, 0.12))
        c.setLineCap(1)
        c.setDash(dash or [])
        c.line(x1, y1, x2, y2)
        c.setDash([])

    def rect(self, x0, y0, x1, y1, w=0.3, stroke=C_FRAME, fill=None):
        c = self.c
        c.setStrokeColorRGB(*stroke)
        c.setLineWidth(w)
        if fill:
            c.setFillColorRGB(*fill)
        c.rect(min(x0, x1), min(y0, y1), abs(x1 - x0), abs(y1 - y0), stroke=1, fill=1 if fill else 0)

    # ------------------------------------------------------------ cornice
    def frame(self, sheet_title, page, pages):
        c = self.c
        c.scale(mm, mm)
        self.rect(5, 5, W - 5, H - 5, 0.5, C_FRAME)
        self.rect(10, 10, W - 10, H - 10, 0.35, C_FRAME)
        cols, rows = 8, 6
        for i in range(cols):
            x = 10 + (W - 20) * (i + 0.5) / cols
            for y in (6.5, H - 8.5):
                self.text(x, y, str(i + 1), 2.2, color=C_FRAME, align="center")
            if i:
                xx = 10 + (W - 20) * i / cols
                self.line(xx, 5, xx, 10, 0.3, C_FRAME)
                self.line(xx, H - 10, xx, H - 5, 0.3, C_FRAME)
        for j in range(rows):
            y = 10 + (H - 20) * (j + 0.5) / rows
            for x in (7.5, W - 7.5):
                self.text(x, y - 1, "FEDCBA"[j], 2.2, color=C_FRAME, align="center")
            if j:
                yy = 10 + (H - 20) * j / rows
                self.line(5, yy, 10, yy, 0.3, C_FRAME)
                self.line(W - 10, yy, W - 5, yy, 0.3, C_FRAME)
        # cartiglio
        x0, y0, x1, y1 = W - 180, 10, W - 10, 44
        self.rect(x0, y0, x1, y1, 0.45, C_FRAME, (1, 1, 1))
        for yy in (21, 32):
            self.line(x0, yy, x1, yy, 0.3, C_FRAME)
        self.line(x0 + 120, y0, x0 + 120, 32, 0.3, C_FRAME)
        m = self.meta
        self.text(x0 + 2, 39.5, "PROGETTO", 1.4, color=C_FRAME)
        self.text(x0 + 2, 34.2, m["project"], 3.0, "SansB")
        self.text(x0 + 2, 28.6, "FOGLIO", 1.4, color=C_FRAME)
        self.text(x0 + 2, 23.4, sheet_title, 2.4, "SansB")
        self.text(x0 + 2, 17.6, "DOCUMENTO / REVISIONE / DATA", 1.4, color=C_FRAME)
        self.text(x0 + 2, 12.4, f'{m["docno"]}   rev. {m["rev"]}   {m["date"]}', 2.2)
        self.text(x0 + 122, 28.6, "PAGINA", 1.4, color=C_FRAME)
        self.text(x0 + 122, 23.4, f"{page} / {pages}", 3.0, "SansB")
        self.text(x0 + 122, 17.6, "FORMATO", 1.4, color=C_FRAME)
        self.text(x0 + 122, 12.4, "A3  -  mm", 2.2)

    # ------------------------------------------------------------ simboli
    def part(self, p):
        T = lambda x, y: (lambda q: (p.x + q[0], p.y + q[1]))(rot_xy(x, y, p.rot))
        s = p.sym
        if s.box:
            bx0, by0, bx1, by1 = s.box_rect
            ax, ay = T(bx0, by0)
            bx, by = T(bx1, by1)
            self.rect(ax, ay, bx, by, 0.0001, C_BODY, C_BODY)
        for x1, y1, x2, y2, w in s.lines:
            self.line(*T(x1, y1), *T(x2, y2), w)
        for x1, y1, x2, y2 in s.rects:
            ax, ay = T(x1, y1)
            bx, by = T(x2, y2)
            self.rect(ax, ay, bx, by, 0.1, C_SYM, C_SYM)
        for x, y, r, w in s.circles:
            cx, cy = T(x, y)
            self.c.setStrokeColorRGB(*C_SYM)
            self.c.setFillColorRGB(*C_SYM)
            self.c.setLineWidth(max(w, 0.15))
            self.c.circle(cx, cy, r, stroke=1, fill=1 if w == 0 else 0)
        for pts in s.polys:
            path = self.c.beginPath()
            q = [T(*pt) for pt in pts]
            path.moveTo(*q[0])
            for pt in q[1:]:
                path.lineTo(*pt)
            path.close()
            self.c.setFillColorRGB(*C_SYM)
            self.c.setStrokeColorRGB(*C_SYM)
            self.c.setLineWidth(0.15)
            self.c.drawPath(path, stroke=1, fill=1)
        for x, y, t, size, al in s.texts:
            self.text(*T(x, y), t, size, color=C_SYM, align=al if al in ("left", "center", "right") else "left")
        for pin in s.pins:
            px, py = p.pin_abs(pin)
            d = p.pin_dir(pin)
            ln = pin.length_mm
            ix, iy = px - d[0] * ln, py - d[1] * ln
            if ln:
                self.line(px, py, ix, iy, 0.2, C_SYM)
            if s.box:
                name = pin.label
                horiz = d[1] == 0
                if horiz:
                    al = "left" if d[0] < 0 else "right"
                    self.text(ix - d[0] * 0.9, iy - 0.6, name, 1.5, color=C_TXT, align=al)
                    self.text((px + ix) / 2, py + 0.35, pin.pad, 1.15, color=C_SYM, align="center")
                else:
                    al = "left" if d[1] > 0 else "right"
                    self.text(ix + 0.6, iy - d[1] * 0.9, name, 1.5, color=C_TXT, align=al, angle=90)
                    self.text(px - 0.35, (py + iy) / 2, pin.pad, 1.15, color=C_SYM, align="center", angle=90)
            if not p.nets.get(pin.name):
                k = 0.7
                self.line(px - k, py - k, px + k, py + k, 0.2, (0.2, 0.2, 0.8))
                self.line(px - k, py + k, px + k, py - k, 0.2, (0.2, 0.2, 0.8))
        (nx, ny), (vx, vy) = text_positions(p)
        self.text(nx, ny, p.ref, 1.778, "SansB", C_TXT)
        self.text(vx, vy, p.value, 1.6, "Sans", C_TXT)

    def sheet(self, sh, page, pages):
        self.frame(sh.title, page, pages)
        for x0, y0, x1, y1, t in sh.frames:
            self.rect(x0, y0, x1, y1, 0.25, (0.55, 0.55, 0.7))
            self.c.setDash([])
            self.text(x0 + 1.27, y1 - 2.8, t, 1.778, "SansB", C_NOTE)
        for x, y, t, size in sh.notes:
            self.text(x, y, t, size, "Sans", C_NOTE)
        for p in sh.parts:
            self.part(p)
        for net, segs in net_segments(sh).items():
            pwr = net in POWER_NETS
            for sg in segs:
                for (x1, y1), (x2, y2) in sg["wires"]:
                    self.line(x1, y1, x2, y2, 0.25, C_WIRE)
                if not sg["label"]:
                    continue
                (x2, y2), d = sg["label"]
                col, font = (C_PWR, "SansB") if pwr else (C_LABEL, "Sans")
                if d == (1, 0):
                    self.text(x2 + 0.3, y2 - 0.6, net, 1.5, font, col)
                elif d == (-1, 0):
                    self.text(x2 - 0.3, y2 - 0.6, net, 1.5, font, col, "right")
                elif d == (0, 1):
                    self.text(x2 + 0.6, y2 + 0.3, net, 1.5, font, col, "left", 90)
                else:
                    self.text(x2 + 0.6, y2 - 0.3, net, 1.5, font, col, "right", 90)
                self.c.setFillColorRGB(*C_WIRE)
                self.c.circle(x2, y2, 0.25, stroke=0, fill=1)
        self.c.showPage()

    # ------------------------------------------------------------ pagine di testo
    def text_page(self, title, page, pages, blocks, cols=2):
        """blocks: lista di (titolo, [righe]) distribuita su colonne."""
        self.frame(title, page, pages)
        self.text(16, H - 22, title, 5.0, "SansB")
        colw = (W - 32) / cols
        x, y = 16, H - 34
        col = 0
        for blk in blocks:
            if blk is None:            # interruzione di colonna esplicita
                col += 1
                x, y = 16 + col * colw, H - 34
                continue
            head, lines = blk
            need = 6 + 4.3 * len(lines)
            if y - need < 50 and col < cols - 1:
                col += 1
                x, y = 16 + col * colw, H - 34
            self.text(x, y, head, 3.0, "SansB", C_NOTE)
            y -= 5.5
            for ln in lines:
                bold = ln.startswith("!")
                self.text(x + 2, y, ln.lstrip("!"), 2.2, "SansB" if bold else "Sans")
                y -= 4.3
            y -= 3
        self.c.showPage()

    def table_page(self, title, page, pages, header, rows, widths, size=1.9):
        self.frame(title, page, pages)
        self.text(16, H - 22, title, 5.0, "SansB")
        y = H - 32
        x0 = 16
        rh = size * 2.05
        self.rect(x0, y - 1.2, x0 + sum(widths), y + rh - 1.2, 0.2, C_FRAME, (0.88, 0.9, 0.96))
        xx = x0
        for h, w in zip(header, widths):
            self.text(xx + 1, y, h, size, "SansB")
            xx += w
        y -= rh
        for i, r in enumerate(rows):
            if i % 2:
                self.rect(x0, y - 1.2, x0 + sum(widths), y + rh - 1.2, 0.01, (0.96, 0.96, 0.96), (0.96, 0.96, 0.96))
            xx = x0
            for cell, w in zip(r, widths):
                s = str(cell)
                while s and pdfmetrics.stringWidth(s, "Sans", size * 1.25) > w - 2:
                    s = s[:-2] + "…"
                self.text(xx + 1, y, s, size)
                xx += w
            y -= rh
        self.c.showPage()

    def save(self):
        self.c.save()
