"""Primitive per tavole meccaniche A3 (ISO 128 / ISO 129 / ISO 7200) su reportlab."""
import math

from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

import mech_hlr as H

for _n, _f in (("Sans", "DejaVuSans.ttf"), ("SansB", "DejaVuSans-Bold.ttf"), ("Mono", "DejaVuSansMono.ttf"),
               ("SansC", "DejaVuSansCondensed.ttf")):
    try:
        pdfmetrics.registerFont(TTFont(_n, f"/usr/share/fonts/truetype/dejavu/{_f}"))
    except Exception:
        pass

W, H_ = 420.0, 297.0
BLACK = (0, 0, 0)
GREY = (0.45, 0.45, 0.45)
LIGHT = (0.7, 0.7, 0.7)
BLUE = (0.1, 0.25, 0.65)
RED = (0.75, 0.1, 0.1)
GREEN = (0.1, 0.5, 0.2)
LW_THICK, LW_THIN = 0.5, 0.25


def fmt(v, dec=2):
    s = f"{v:.{dec}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


class Drawing:
    def __init__(self, path, meta):
        self.c = canvas.Canvas(path, pagesize=landscape(A3))
        self.c.setTitle(meta["title"])
        self.c.setAuthor("Generato con Claude Code")
        self.c.setSubject(meta["subject"])
        self.meta = meta
        self.page = 0

    # ------------------------------------------------------------------ primitive
    def stroke(self, color=BLACK, lw=LW_THIN, dash=None):
        c = self.c
        c.setStrokeColorRGB(*color)
        c.setLineWidth(lw)
        c.setLineCap(1)
        c.setLineJoin(1)
        c.setDash(dash or [])

    def line(self, x1, y1, x2, y2, lw=LW_THIN, color=BLACK, dash=None):
        self.stroke(color, lw, dash)
        self.c.line(x1, y1, x2, y2)
        self.c.setDash([])

    def poly(self, pts, lw=LW_THIN, color=BLACK, dash=None, close=False, fill=None):
        if len(pts) < 2:
            return
        self.stroke(color, lw, dash)
        p = self.c.beginPath()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        if close:
            p.close()
        if fill:
            self.c.setFillColorRGB(*fill)
        self.c.drawPath(p, stroke=1, fill=1 if fill else 0)
        self.c.setDash([])

    def rect(self, x0, y0, x1, y1, lw=LW_THIN, color=BLACK, fill=None):
        self.stroke(color, lw)
        if fill:
            self.c.setFillColorRGB(*fill)
        self.c.rect(x0, y0, x1 - x0, y1 - y0, stroke=1, fill=1 if fill else 0)

    def circle(self, x, y, r, lw=LW_THIN, color=BLACK, fill=None, dash=None):
        self.stroke(color, lw, dash)
        if fill:
            self.c.setFillColorRGB(*fill)
        self.c.circle(x, y, r, stroke=1, fill=1 if fill else 0)
        self.c.setDash([])

    def text(self, x, y, s, h=2.5, font="Sans", color=BLACK, align="left", angle=0):
        """h = altezza delle maiuscole in mm."""
        c = self.c
        size = h / 0.72
        c.saveState()
        c.setFillColorRGB(*color)
        c.setFont(font, size)
        c.translate(x, y)
        if angle:
            c.rotate(angle)
        w = pdfmetrics.stringWidth(s, font, size)
        dx = {"left": 0, "center": -w / 2, "right": -w}[align]
        c.drawString(dx, 0, s)
        c.restoreState()
        return w

    def twidth(self, s, h=2.5, font="Sans"):
        return pdfmetrics.stringWidth(s, font, h / 0.72)

    def arrow(self, x, y, ang, L=2.8, color=BLACK):
        """Freccia chiusa con la punta in (x, y), rivolta verso ang (rad)."""
        a1, a2 = ang + math.pi - 0.17, ang + math.pi + 0.17
        pts = [(x, y), (x + L * math.cos(a1), y + L * math.sin(a1)), (x + L * math.cos(a2), y + L * math.sin(a2))]
        self.c.setFillColorRGB(*color)
        self.poly(pts, 0.1, color, close=True, fill=color)

    # ------------------------------------------------------------------ foglio
    def new_sheet(self, number, title, scale, total, material="-", finish="-", mass="-"):
        if self.page:
            self.c.showPage()
        self.page += 1
        c = self.c
        c.scale(mm, mm)
        self.rect(5, 5, W - 5, H_ - 5, 0.35, GREY)
        self.rect(10, 10, W - 10, H_ - 10, 0.7)
        # griglia di riferimento
        for i in range(8):
            x = 10 + (W - 20) * (i + 0.5) / 8
            for y in (6.3, H_ - 8.7):
                self.text(x, y, str(i + 1), 2.2, color=GREY, align="center")
            if i:
                xx = 10 + (W - 20) * i / 8
                self.line(xx, 5, xx, 10, 0.25, GREY)
                self.line(xx, H_ - 10, xx, H_ - 5, 0.25, GREY)
        for j in range(6):
            y = 10 + (H_ - 20) * (j + 0.5) / 6
            for x in (7.5, W - 7.5):
                self.text(x, y - 1, "FEDCBA"[j], 2.2, color=GREY, align="center")
            if j:
                yy = 10 + (H_ - 20) * j / 6
                self.line(5, yy, 10, yy, 0.25, GREY)
                self.line(W - 10, yy, W - 5, yy, 0.25, GREY)
        # cartiglio (ISO 7200)
        m = self.meta
        x0, y0, x1, y1 = W - 190, 10, W - 10, 56
        self.rect(x0, y0, x1, y1, 0.7, BLACK, (1, 1, 1))
        rows = [y0 + 11, y0 + 22, y0 + 33]
        for yy in rows:
            self.line(x0, yy, x1, yy, 0.35)
        self.line(x0 + 120, y0, x0 + 120, y1, 0.35)
        self.line(x0 + 150, y0, x0 + 150, rows[1], 0.35)
        self.line(x0 + 60, rows[1], x0 + 60, y1 - 13, 0.35)

        def fld(x, y, lab, val, h=2.5, font="Sans"):
            self.text(x + 1.5, y + 7.6, lab, 1.5, color=GREY)
            self.text(x + 1.5, y + 2.4, val, h, font)
        self.text(x0 + 1.5, y1 - 4.5, "PROGETTO", 1.5, color=GREY)
        self.text(x0 + 1.5, y1 - 10.2, m["project"], 3.0, "SansB")
        fld(x0, rows[1], "MATERIALE", material, 2.2)
        fld(x0 + 60, rows[1], "TRATTAMENTO", finish, 2.0, "Sans")
        fld(x0, rows[0], "TITOLO", title, 3.0, "SansB")
        fld(x0, y0, "N. DISEGNO / REV. / DATA", f'{m["docno"]}-{number:02d}   rev. {m["rev"]}   {m["date"]}', 2.5)
        fld(x0 + 120, rows[2], "TOLLERANZE GENERALI", "ISO 2768-mK", 2.4)
        fld(x0 + 120, rows[1], "SCALA", scale, 3.0, "SansB")
        fld(x0 + 150, rows[1], "MASSA", mass, 2.4)
        fld(x0 + 120, rows[0], "FOGLIO / FORMATO", f"{self.page} / {total}      A3", 2.6)
        fld(x0 + 120, y0, "QUOTE IN mm  -  Ra 3,2", "metodo E (ISO 5456-2)", 2.0)
        self.proj_symbol(x0 + 170, rows[2] + 6.5)
        return x0

    def proj_symbol(self, cx, cy):
        """Simbolo del metodo di proiezione europeo (primo diedro)."""
        s = 0.9
        # vista laterale del tronco di cono (a sinistra) e vista frontale (cerchi, a destra) -> metodo E
        self.poly([(cx - 9 * s, cy - 2.5 * s), (cx - 9 * s, cy + 2.5 * s), (cx - 3 * s, cy + 4.5 * s),
                   (cx - 3 * s, cy - 4.5 * s)], 0.35, close=True)
        self.circle(cx + 4.5 * s, cy, 4.5 * s, 0.35)
        self.circle(cx + 4.5 * s, cy, 2.5 * s, 0.35)
        self.line(cx - 11 * s, cy, cx + 10.5 * s, cy, 0.18, dash=[3, 1, 0.5, 1])

    def view_label(self, x, y, s, scale=None):
        self.text(x, y, s, 3.5, "SansB", align="center")
        if scale:
            self.text(x, y - 4.2, scale, 2.5, align="center")

    def table(self, x, y, cols, rows, h=2.2, rh=4.6, head=True, font="Sans"):
        """cols: [(titolo, larghezza)]; disegna verso il basso partendo da y (bordo superiore)."""
        wt = sum(w for _t, w in cols)
        n = len(rows) + (1 if head else 0)
        self.rect(x, y - n * rh, x + wt, y, 0.35)
        yy = y
        if head:
            self.rect(x, y - rh, x + wt, y, 0.35, BLACK, (0.9, 0.9, 0.9))
            xx = x
            for t, w in cols:
                self.text(xx + 1.2, yy - rh + 1.4, t, h, "SansB")
                xx += w
            yy -= rh
        for r in rows:
            xx = x
            for (t, w), v in zip(cols, r):
                self.text(xx + 1.2, yy - rh + 1.4, str(v), h, font)
                xx += w
            yy -= rh
            self.line(x, yy, x + wt, yy, 0.15, GREY)
        xx = x
        for _t, w in cols[:-1]:
            xx += w
            self.line(xx, y, xx, y - n * rh, 0.15, GREY)
        return y - n * rh

    def paragraph(self, x, y, txt, width, h=2.3, lead=1.55, font="Sans", color=BLACK):
        """Testo a capo automatico. Ritorna la y dopo l'ultima riga."""
        for par in txt.split("\n"):
            words = par.split(" ")
            line = ""
            for w_ in words:
                t = (line + " " + w_).strip()
                if self.twidth(t, h, font) > width and line:
                    self.text(x, y, line, h, font, color)
                    y -= h * lead + 0.6
                    line = w_
                else:
                    line = t
            self.text(x, y, line, h, font, color)
            y -= h * lead + 0.6
        return y

    def save(self):
        self.c.save()


class View:
    """Vista ortogonale: proiezione HLR di solidi, posizionata sul foglio con scala k."""

    def __init__(self, dwg, view, ox, oy, k, u0=0.0, v0=0.0):
        self.d, self.view, self.ox, self.oy, self.k, self.u0, self.v0 = dwg, view, ox, oy, k, u0, v0
        self.clip = None

    def T(self, u, v):
        return self.ox + (u - self.u0) * self.k, self.oy + (v - self.v0) * self.k

    def P(self, p3):
        return self.T(*H.proj(self.view, p3))

    def uv(self, p3):
        return H.proj(self.view, p3)

    def _begin_clip(self):
        if self.clip:
            c = self.d.c
            c.saveState()
            x0, y0, x1, y1 = self.clip
            p = c.beginPath()
            p.rect(x0, y0, x1 - x0, y1 - y0)
            c.clipPath(p, stroke=0, fill=0)

    def _end_clip(self):
        if self.clip:
            self.d.c.restoreState()

    def lines(self, polylines, lw=LW_THICK, color=BLACK, dash=None):
        self._begin_clip()
        for pl in polylines:
            self.d.poly([self.T(u, v) for u, v in pl], lw, color, dash)
        self._end_clip()

    def draw(self, shape, hidden=True, lw=LW_THICK, color=BLACK, hcolor=None):
        vis, hid = H.hlr(shape, self.view, hidden)
        if hidden:
            self.lines(hid, LW_THIN, hcolor or color, [1.6, 0.9])
        self.lines(vis, lw, color)
        return vis, hid

    def section(self, shape, depth, lw=LW_THICK, color=BLACK, hatch_ang=45, hatch_step=2.0):
        vis, faces = H.section(shape, self.view, depth)
        self._begin_clip()
        for rings in faces:
            self.hatch(rings, hatch_ang, hatch_step, color)
        self._end_clip()
        self.lines(vis, lw, color)

    def hatch(self, rings, ang=45, step=2.0, color=BLACK):
        c = self.d.c
        c.saveState()
        p = c.beginPath()
        allpts = []
        for r in rings:
            pts = [self.T(u, v) for u, v in r]
            allpts += pts
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            p.close()
        c.clipPath(p, stroke=0, fill=0, fillMode=0)   # even-odd
        xs = [q[0] for q in allpts]
        ys = [q[1] for q in allpts]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        L = (x1 - x0) + (y1 - y0) + 10
        a = math.radians(ang)
        self.d.stroke(color, 0.18)
        t = -L
        while t < L:
            cx, cy = x0 + t * math.cos(a + math.pi / 2), y0 + t * math.sin(a + math.pi / 2)
            c.line(cx - L * math.cos(a), cy - L * math.sin(a), cx + L * math.cos(a), cy + L * math.sin(a))
            t += step
        c.restoreState()

    # ------------------------------------------------------------------ quotatura (coordinate di vista u, v)
    def dim(self, a, b, at, orient="h", text=None, prefix="", color=BLACK, h=2.5, side=1):
        """Quota lineare tra i punti a e b (u, v). orient 'h': distanza in u, linea di quota a v = at.
        'v': distanza in v, linea a u = at."""
        d = self.d
        if orient == "h":
            val = abs(b[0] - a[0])
            p1, p2 = self.T(a[0], at), self.T(b[0], at)
            e1, e2 = self.T(*a), self.T(*b)
            sgn = 1 if p1[1] >= e1[1] else -1
            for e, p in ((e1, p1), (e2, p2)):
                sg = 1 if p[1] >= e[1] else -1
                if abs(p[1] - e[1]) > 1.2:
                    d.line(e[0], e[1] + sg * 1.0, p[0], p[1] + sg * 1.8, 0.18, color)
        else:
            val = abs(b[1] - a[1])
            p1, p2 = self.T(at, a[1]), self.T(at, b[1])
            e1, e2 = self.T(*a), self.T(*b)
            sgn = 1
            for e, p in ((e1, p1), (e2, p2)):
                sg = 1 if p[0] >= e[0] else -1
                if abs(p[0] - e[0]) > 1.2:
                    d.line(e[0] + sg * 1.0, e[1], p[0] + sg * 1.8, p[1], 0.18, color)
        _ = sgn
        s = text if text is not None else prefix + fmt(val)
        L = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
        if L < 0.01:
            return
        ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
        tw = d.twidth(s, h)
        d.line(*p1, *p2, 0.18, color)
        if L > 7.0:
            d.arrow(*p1, ang + math.pi, color=color)
            d.arrow(*p2, ang, color=color)
        else:
            d.arrow(*p1, ang, color=color)
            d.arrow(*p2, ang + math.pi, color=color)
            d.line(p1[0] - 5 * math.cos(ang), p1[1] - 5 * math.sin(ang), *p1, 0.18, color)
            d.line(*p2, p2[0] + 5 * math.cos(ang), p2[1] + 5 * math.sin(ang), 0.18, color)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        if L < tw + 6:
            # testo fuori, a destra/sopra
            mx = p2[0] + (tw / 2 + 6) * math.cos(ang)
            my = p2[1] + (tw / 2 + 6) * math.sin(ang)
        deg = math.degrees(ang)
        if deg > 90.01 or deg < -89.99:
            deg += 180
        off = 0.9
        nx, ny = -math.sin(math.radians(deg)), math.cos(math.radians(deg))
        d.text(mx + nx * off * side, my + ny * off * side - (h if side < 0 else 0), s, h, color=color,
               align="center", angle=deg)

    def leader(self, p, dx, dy, s, h=2.5, color=BLACK, arrow=True, dot=False, lines=None):
        """Linea di richiamo dal punto p (u, v) verso un testo spostato di (dx, dy) mm sul foglio."""
        d = self.d
        x, y = self.T(*p)
        tx, ty = x + dx, y + dy
        d.line(x, y, tx, ty, 0.18, color)
        if arrow:
            d.arrow(x, y, math.atan2(y - ty, x - tx), color=color)
        if dot:
            d.circle(x, y, 0.5, 0.1, color, color)
        txt = [s] + (lines or [])
        w = max(d.twidth(t, h) for t in txt)
        sh = 1 if dx >= 0 else -1
        d.line(tx, ty, tx + sh * (w + 1.5), ty, 0.18, color)
        for i, t in enumerate(txt):
            d.text(tx + (0.8 if sh > 0 else -w - 0.8), ty + 0.8 - i * (h + 1.4), t, h, color=color)

    def center_mark(self, p, r, color=BLACK, ext=2.0):
        x, y = self.T(*p)
        R = r * self.k + ext
        self.d.line(x - R, y, x + R, y, 0.18, color, [6, 1, 1, 1])
        self.d.line(x, y - R, x, y + R, 0.18, color, [6, 1, 1, 1])

    def axis(self, a, b, color=BLACK):
        self.d.line(*self.T(*a), *self.T(*b), 0.18, color, [6, 1, 1, 1])

    def balloon(self, p, dx, dy, n, color=BLACK):
        d = self.d
        x, y = self.T(*p)
        tx, ty = x + dx, y + dy
        ang = math.atan2(ty - y, tx - x)
        d.line(x, y, tx - 3.6 * math.cos(ang), ty - 3.6 * math.sin(ang), 0.18, color)
        d.circle(x, y, 0.55, 0.1, color, color)
        d.circle(tx, ty, 3.6, 0.3, color, (1, 1, 1))
        d.text(tx, ty - 1.25, str(n), 2.5, "SansB", color, align="center")

    def section_line(self, a, b, label, toward):
        """Traccia di sezione da a a b (u, v), con frecce verso `toward` (angolo in gradi sul foglio)."""
        d = self.d
        p1, p2 = self.T(*a), self.T(*b)
        d.line(*p1, *p2, 0.25, BLACK, [8, 1.5, 1.5, 1.5])
        ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
        for p, s in ((p1, -1), (p2, 1)):
            e = (p[0] + s * 4 * math.cos(ang), p[1] + s * 4 * math.sin(ang))
            d.line(*p, *e, 0.7)
            ta = math.radians(toward)
            q = (e[0] + 5 * math.cos(ta), e[1] + 5 * math.sin(ta))
            d.line(*e, *q, 0.25)
            d.arrow(*q, ta)
            d.text(q[0] + 2.5 * math.cos(ta) + s * 1.8 * math.cos(ang), q[1] + 2.5 * math.sin(ta) - 1.7, label, 4.0,
                   "SansB", align="center")
