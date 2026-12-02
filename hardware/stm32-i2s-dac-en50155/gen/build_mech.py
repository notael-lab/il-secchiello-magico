"""Progettazione meccanica: contenitore IP67 in alluminio per la scheda HW-AUD.
Genera i file STEP (corpo, coperchio, assieme) e le tavole meccaniche in PDF.
Uso:  python3 build_mech.py"""
import math
import os

import cadquery as cq

import design as D
import mech_checks as C
import mech_model as M
from mech_draw import BLACK, BLUE, GREEN, GREY, RED, Drawing, View, fmt

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "STM32_I2S_DAC_EN50155"
TOTAL = 7
MAT = "EN AW-6082 T6 (EN 573-3)"
FIN = "Cr(III) + polvere RAL 7035"


def comp_all(names, asm):
    return cq.Compound.makeCompound([s for n in names for s in asm[n][0].vals()])


# ====================================================================== 1 - complessivo
def sheet_overview(d, asm, masses):
    d.new_sheet(1, "Complessivo - viste esterne", "1:2", TOTAL, MAT, FIN, f"{masses['totale']:.1f} kg")
    k = 0.5
    ext = comp_all(["corpo", "coperchio", "light_pipe", "viti_coperchio", "X1", "X2", "X3", "VENT"], asm)

    # ---- vista frontale (lato X1)
    fv = View(d, "front", 172.0, 222.0, k)
    fv.draw(ext, hidden=False)
    d.view_label(fv.T(85, 0)[0], 280, "VISTA A  (lato alimentazione)")
    fv.dim((-20, 0), (190, 0), -22, "h")
    fv.dim((0, 8), (170, 8), -11, "h")
    fv.dim((-20, 0), (-20, M.HB + M.HL), -30, "v")
    fv.dim((0, 0), (0, M.HB), -12, "v")
    fv.dim((190, 0), (190, M.FL_T), 198, "v")
    fv.dim((0, M.Z_CONN), (40, M.Z_CONN), 64, "h")
    fv.dim((0, M.Z_CONN), (140, M.Z_CONN), 74, "h")
    fv.dim((170, 0), (170, M.Z_CONN), 208, "v")
    for lab, x in (("X1", 40), ("VENT", 140)):
        d.text(*fv.T(x, 37), lab, 2.2, "SansB", BLUE, "center")

    # ---- vista laterale destra (lato X2/X3), metodo E: a sinistra della frontale
    rv = View(d, "right", 30.0, 222.0, k)
    rv.draw(ext, hidden=False)
    d.view_label(rv.T(90, 0)[0], 280, "VISTA B  (lato segnali)")
    rv.dim((0, M.Z_CONN), (M.CUTOUTS[2].pos, M.Z_CONN), 70, "h")
    rv.dim((0, M.Z_CONN), (M.CUTOUTS[3].pos, M.Z_CONN), 80, "h")
    rv.dim((0, 0), (180, 0), -14, "h")
    d.text(*rv.T(M.CUTOUTS[2].pos, 37), "X2", 2.2, "SansB", BLUE, "center")
    d.text(*rv.T(M.CUTOUTS[3].pos, 40.5), "X3", 2.2, "SansB", BLUE, "center")

    # ---- vista dall'alto (sotto la frontale)
    tv = View(d, "top", 172.0, 100.0, k)
    tv.draw(comp_all(["corpo", "coperchio", "light_pipe", "viti_coperchio", "X1", "X2", "X3", "VENT"], asm),
            hidden=False)
    d.view_label(tv.T(85, 0)[0], 82, "VISTA C  (dall'alto)")
    tv.dim((-20, 180), (190, 180), 196, "h")
    tv.dim((-10, M.SLOTS[1][1]), (180, M.SLOTS[1][1]), 188, "h")
    tv.dim((190, 0), (190, 180), 204, "v")
    tv.dim((180, M.SLOTS[0][1]), (180, M.SLOTS[1][1]), 214, "v")
    tv.dim((-10, 0), (-10, M.SLOTS[0][1]), -28, "v")
    tv.leader(M.SLOTS[0], 12, -7, f"4x asola {fmt(M.SLOT_W)}x{fmt(M.SLOT_L + M.SLOT_W)}", 2.2)
    tv.leader(M.EARTH, 10, 10, "terra M6", 2.2)
    L = M.led_xy()
    tv.leader(L["D13"], 14, 18, "light pipe LED (6x)", 2.2)
    tv.leader((125, 40), 40, -10, "targa dati 70x30", 2.2)
    d.rect(*tv.T(90, 25), *tv.T(160, 55), 0.18, GREY)

    # ---- assonometria
    iv = View(d, "iso", 296.0, 205.0, 0.4, 0, 0)
    iv.draw(comp_all(list(asm), asm), hidden=False, lw=0.35)
    d.view_label(350, 280, "ASSONOMETRIA ISOMETRICA", "(non in scala)")

    # ---- tabelle
    y = 188
    d.text(15, y + 2, "INTERFACCE A PANNELLO", 3.0, "SansB")
    y = d.table(15, y, [("Rif.", 12), ("Tipo", 66), ("Funzione", 34), ("Grado IP", 22)], [
        ("X1", "M12 cod. A, 4 poli maschio, M16x1,5", "24 VDC + PE", "IP67/IP68"),
        ("X2", "M12 cod. A, 5 poli femmina, schermato", "uscita audio", "IP67/IP68"),
        ("X3", "USB 2.0 tipo B, con tappo a vite", "manutenzione", "IP67 (tappo)"),
        ("VENT", "valvola ePTFE M12x1,5", "compensaz.", "IP68"),
        ("PE", "punto di terra M6 su flangia", "EN 50153", "-")], 2.1, 4.4)
    y -= 7
    d.text(15, y + 2, "SEGNALAZIONI (light pipe sul coperchio)", 3.0, "SansB")
    rows = [(LED, M.LED_LABEL[LED], M.LED_COLOR[LED]) for LED in M.LED_REFS]
    y = d.table(15, y, [("LED", 12), ("Marcatura", 20), ("Colore", 17), ("Significato", 85)], [
        (r, lab, col, {"24V IN": "ingresso 24 V presente (primario)", "3V3": "alimentazione logica",
                       "RUN": "heartbeat firmware 1 Hz", "ERR": "guasto / watchdog",
                       "AUDIO": "stream I2S attivo", "USB": "collegamento USB enumerato"}[lab])
        for r, lab, col in rows], 2.1, 4.4)
    y -= 7
    d.text(15, y + 2, "NOTE", 3.0, "SansB")
    d.paragraph(15, y - 3, "1. Grado di protezione IP67 secondo EN 60529 con connettori accoppiati o "
                "protetti dai tappi. 2. Montaggio a parete o su piastra con 4 viti M6 A4; installazione "
                "preferita con il lato A (X1, valvola) verso il basso. 3. Collegare il punto di terra M6 "
                "alla massa del veicolo con treccia >= 6 mm2 (EN 50153). 4. Disegni di dettaglio: fogli 3-6; "
                "note tecniche e verifiche: foglio 7.", 134, 2.1)


# ====================================================================== 2 - esploso e distinta
BOM = [
    (1, "Corpo", "fresato dal pieno, EN AW-6082 T6, foglio 4", 1),
    (2, "Coperchio", "fresato, EN AW-6082 T6, foglio 5", 1),
    (3, "Guarnizione a cordone", "VMQ D2,5 60 ShA, anello vulcanizzato L 609, EN 45545-2 HL3", 1),
    (4, "Vite coperchio", "ISO 7380-1 M4x16 A4-70 + frenafiletti medio", 16),
    (5, "Scheda elettronica", "HW-AUD-001 / -002, 100x100x1,6", 1),
    (6, "Vite scheda", "ISO 14583 M3x8 A4 + rondella ISO 7092 3", 4),
    (7, "Tampone elastico", "silicone D12x3 50 ShA, adesivo, EN 45545-2", 1),
    (8, "X1 connettore 24 VDC", "M12 A 4p maschio, montaggio frontale M16x1,5, O-ring", 1),
    (9, "X2 connettore audio", "M12 A 5p femmina schermato, M16x1,5, O-ring", 1),
    (10, "X3 connettore USB", "USB 2.0 B IP67 con tappo, cavo interno USB-B 90 gradi", 1),
    (11, "Valvola di compensazione", "membrana ePTFE M12x1,5, IP68, con O-ring e dado", 1),
    (12, "Light pipe 5 vie", "PC trasparente V-0, D3, passo 6, con flangia", 1),
    (13, "Light pipe singolo", "PC trasparente V-0, D3, con flangia", 1),
    (14, "Guarnizione light pipe", "silicone piatto 1 mm, fustellata", 2),
    (15, "Piastrina di serraggio", "Al 2 mm + 2 viti ISO 7045 M3x6 A2", 2),
    (16, "Terra esterna", "vite M6x16 A4, 2 rondelle, rondella dentata, dado", 1),
    (17, "Terra interna", "vite M4x8 A2 + rondella dentata + capocorda", 1),
    (18, "Cablaggio interno", "W1, W2, W3 - vedi foglio 3", 1),
    (19, "Tappi di protezione", "M12 (per X1 e X2 non collegati), con catenella", 2),
    (20, "Targa dati", "poliestere stampato, adesivo, EN 45545-2", 1),
]


def sheet_exploded(d, asm_x, masses):
    d.new_sheet(2, "Esploso e distinta materiali", "1:2", TOTAL, "vedi distinta", "-", f"{masses['totale']:.1f} kg")
    iv = View(d, "iso", 40.0, 140.0, 0.6, 0, 0)
    names = list(asm_x)
    iv.draw(comp_all(names, asm_x), hidden=False, lw=0.35)
    d.view_label(130, 280, "ESPLOSO ASSONOMETRICO", "(non in scala)")
    E = 70.0
    s = M.screw_positions()
    L = M.led_xy()
    xb, yb = M.b2e(*M.SUPPORT)
    anchors = {
        1: ((0, 90, 30), -18, 0), 2: ((170, 90, M.HB + M.HL + E), 18, 6), 3: ((85, 180 - M.GROOVE_OFF, M.HB), 26, 28),
        4: ((s[-1][0], s[-1][1], M.HB + M.HL + 1.8 * E + 2.2), 16, 8),
        5: ((M.BOARD_X0 + 100, M.BOARD_Y0 + 20, M.Z_TOP_PCB), 26, -14),
        6: ((M.BOARD_X0 + 96, M.BOARD_Y0 + 4, M.Z_TOP_PCB + 2), 30, -22),
        7: ((xb, yb, M.FLOOR + 8), -40, -36), 8: ((40, -10, M.Z_CONN), -22, -10),
        9: ((M.OX + 10, M.CUTOUTS[2].pos, M.Z_CONN), 18, -8), 10: ((M.OX + 12, M.CUTOUTS[3].pos, M.Z_CONN + 10), 18, 6),
        11: ((140, -5, M.Z_CONN), 6, -22), 12: ((L["D13"][0], L["D13"][1], M.HB + 20 + E), -18, 14),
        13: ((L["D4"][0], L["D4"][1], M.HB + 10 + E), -38, 10),
        17: ((M.EARTH_IN[0], M.EARTH_IN[1], M.FLOOR + M.EARTH_IN_H), -30, -6),
    }
    for n, (p, dx, dy) in anchors.items():
        iv.balloon(iv.uv(p), dx, dy, n)
    # distinta (sopra il cartiglio)
    rows = [(str(n), a, b, str(q)) for n, a, b, q in BOM][::-1]
    d.text(230, 60 + 4.6 * (len(rows) + 1) + 3, "DISTINTA MATERIALI MECCANICI", 3.0, "SansB")
    d.table(230, 60 + 4.6 * (len(rows) + 1), [("Pos.", 10), ("Denominazione", 40), ("Descrizione / norma", 115),
                                               ("Q.ta", 15)], rows, 2.0, 4.6)
    d.paragraph(20, 40, "Codici costruttore dei connettori, della valvola e dei light pipe da definire con "
                "l'ufficio acquisti: i requisiti sono in nota tecnica (foglio 7). Le forature del corpo sono "
                "dimensionate per le famiglie M12 con filetto di fissaggio M16x1,5 e per i connettori USB "
                "IP67 con foro da 22,5 mm.", 195, 2.2)


# ====================================================================== 3 - assieme interno
def sheet_interior(d, asm, chk):
    d.new_sheet(3, "Assieme interno e cablaggio", "1:1", TOTAL, "-", "-", "-")
    v = View(d, "top", 42.0, 74.0, 1.0)
    v.draw(asm["corpo"][0], hidden=False, lw=0.45)
    # scheda: contorno, courtyard, zone di isolamento
    import pcb_board as B
    from shapely.geometry import box as sbox
    x0, y0 = M.BOARD_X0, M.BOARD_Y0
    d.poly([v.T(x0, y0), v.T(x0 + 100, y0), v.T(x0 + 100, y0 + 100), v.T(x0, y0 + 100)], 0.4, GREEN, close=True,
           fill=(0.92, 0.97, 0.92))
    pri = B.ZONES["PRI"].intersection(sbox(0, 0, 100, 100))
    d.poly([v.T(x + x0, y + y0) for x, y in pri.exterior.coords], 0.15, RED, close=True, fill=(1.0, 0.9, 0.9))
    for ref, p in B.parts().items():
        cy = B.courtyard(p)
        d.poly([v.T(x + x0, y + y0) for x, y in cy.exterior.coords], 0.15, GREY, close=True)
        if M.HEIGHT.get(p.pkg, 0) > 4 or ref in ("J1", "J3", "J4", "U4", "U5", "J2", "D4"):
            cx, cyy = cy.centroid.x, cy.centroid.y
            d.text(*v.T(cx + x0, cyy + y0 - 0.8), ref, 2.0, "SansB", GREY, "center")
    d.text(*v.T(x0 + 27, y0 + 41.3), "PRIMARIO 24 V", 2.2, "SansB", RED, "center")
    for bx, by in M.board_holes():
        v.center_mark(M.b2e(bx, by), 3.5)
    xb, yb = M.b2e(*M.SUPPORT)
    d.circle(*v.T(xb, yb), M.SUPPORT_D / 2, 0.25, BLUE, dash=[1.5, 0.8])
    v.leader((xb + 4, yb - 4), 30, -14, "7 tampone elastico", 2.2, BLUE)
    for name in ("X1", "X2", "X3", "VENT"):
        v.draw(asm[name][0], hidden=False, lw=0.4)
    # cablaggio
    W1 = [[(40, 26), (40, 31), (38, 35), (38, 37.5)], [(42, 26), (43.1, 31), (43.1, 37.5)]]
    for pl in W1:
        d.poly([v.T(*p) for p in pl], 0.9, RED)
    d.poly([v.T(*p) for p in [(37, 26), (30, 27), (M.EARTH_IN[0] + 3, M.EARTH_IN[1] + 2)]], 0.9, (0.6, 0.6, 0.0))
    W2 = [[(144, 101), (134, 100), (122.5, 99.5)], [(144, 103), (134, 103.3), (122.5, 103.3)],
          [(144, 105), (134, 106.5), (122.5, 107.1)]]
    for pl in W2:
        d.poly([v.T(*p) for p in pl], 0.7, BLUE)
    W3 = [(106, 137.5), (106, 150), (114, 154), (130, 152), (138, 143), (144, 143)]
    d.poly([v.T(*p) for p in W3], 1.6, (0.3, 0.3, 0.3))
    d.rect(*v.T(100, 137.5), *v.T(112, 152), 0.3, BLACK, (0.85, 0.85, 0.85))
    v.leader((34, 31), -20, 8, "W1 (0,5 mm2)", 2.2, RED)
    v.leader((26, 26), -6, -24, "W3 PE", 2.2, (0.6, 0.6, 0.0))
    v.leader((130, 103.3), 6, -32, "W2 (schermato)", 2.2, BLUE)
    v.leader((125, 152.5), 4, 14, "W4 cavo USB, spina B 90 gradi", 2.2)
    v.leader(M.EARTH_IN, -14, -12, "17 terra interna M4", 2.2)
    v.leader(M.b2e(*M.board_holes()[0]), -26, 20, "MH1: PE su distanziale", 2.2)
    # distanze di isolamento verso l'involucro (PE)
    v.dim((12, 50), (M.BOARD_X0 + chk["pri_xmin"], 50), 50, "h", color=RED, h=2.2)
    v.dim((60, 12), (60, M.BOARD_Y0 + chk["pri_ymin"]), 60, "v", color=RED, h=2.2)
    v.dim((M.BOARD_X0, 160), (M.BOARD_X0 + 100, 160), 160, "h", h=2.2)
    L = M.led_xy()
    v.leader(L["D10"], 4, 16, "LED D5, D10-D13", 2.0, GREY)
    v.dim((12, 160), (M.BOARD_X0, 160), 160, "h", h=2.2)
    v.dim((150, M.BOARD_Y0), (150, M.BOARD_Y0 + 100), 150, "v", h=2.2)
    v.dim((150, 12), (150, M.BOARD_Y0), 150, "v", h=2.2)
    d.view_label(v.T(85, 0)[0], 282, "VISTA DALL'ALTO SENZA COPERCHIO", "(scala 1:1)")

    # tabelle cablaggio
    X = 262
    y = 270
    d.text(X, y + 2, "CABLAGGIO INTERNO", 3.0, "SansB")
    y = d.table(X, y, [("Filo", 11), ("Da", 14), ("A", 22), ("Segnale", 26), ("Sez. / tipo", 37), ("L", 10)], [
        ("W1a", "X1.1", "J1.1", "+24V (VIN_P)", "0,5 mm2 EN 50306-2", "60"),
        ("W1b", "X1.3", "J1.2", "0V (VIN_N)", "0,5 mm2 EN 50306-2", "60"),
        ("W3", "X1.4", "terra int.", "PE", "0,75 mm2 G/V, occhiello", "50"),
        ("W2a", "X2.1", "J3.1", "AOUT_L", "2x0,25 + schermo", "50"),
        ("W2b", "X2.2", "J3.3", "AOUT_R", "EN 50306-4", "50"),
        ("W2c", "X2.3", "J3.2", "AGND", "", "50"),
        ("W2s", "X2.5", "corpo X2", "schermo", "360 gradi sul pressacavo", "-"),
        ("W4", "X3", "J4", "USB 2.0", "cavo del connettore", "150")], 2.0, 4.3)
    y -= 8
    d.text(X, y + 2, "PIEDINATURA CONNETTORI (lato pannello)", 3.0, "SansB")
    y = d.table(X, y, [("Pin", 10), ("X1 (M12 A 4p maschio)", 55), ("X2 (M12 A 5p femmina)", 55)], [
        ("1", "+24 VDC", "LINE OUT L"), ("2", "n.c.", "LINE OUT R"), ("3", "0 V", "AGND"),
        ("4", "PE", "n.c."), ("5", "-", "schermo"), ("ghiera", "corpo (PE)", "corpo (PE)")], 2.0, 4.3)
    y -= 8
    d.text(X, y + 2, "SEQUENZA DI MONTAGGIO", 3.0, "SansB")
    d.paragraph(X, y - 3, "1. Montare X1, X2, X3 e la valvola con i loro O-ring sulla faccia esterna; serrare i "
                "dadi interni alla coppia del costruttore. 2. Incollare il tampone 7 sul distanziale centrale. "
                "3. Cablare W1-W4 sulla scheda fuori dal contenitore (morsetti J1, J3). 4. Inserire la scheda, "
                "serrare le 4 viti M3 a 0,8 Nm, partendo da MH1. 5. Collegare W3 alla terra interna. "
                "6. Verifiche elettriche (continuità PE <= 0,1 ohm, isolamento, vedi foglio 7). 7. Montare "
                "la guarnizione nella cava del coperchio, chiudere con le 16 viti M4 a 2,2 Nm in sequenza "
                "incrociata.", 146, 2.0)
    d.paragraph(20, 50, "Rosso: zona del primario 24 V sulla scheda. Le quote in rosso sono le distanze minime "
                f"tra il rame del primario e la parete (PE): richiesto >= 4 mm (EN 50124-1, come sulla scheda). "
                f"Distanza dal fondo {fmt(chk['pri_floor'])} mm, dal coperchio {fmt(chk['lid_gap'], 1)} mm.",
                200, 2.1, color=RED)


# ====================================================================== 4 - corpo
def hole_table_body():
    rows = []
    for i, (x, y) in enumerate(M.screw_positions(), 1):
        rows.append((f"A{i}", fmt(x), fmt(y), fmt(M.HB), f"M4-6H prof. {fmt(M.SCREW_THR)}, foro D3,3x{fmt(M.SCREW_DRILL)}"))
    for i, (bx, by) in enumerate(M.board_holes(), 1):
        x, y = M.b2e(bx, by)
        rows.append((f"B{i}", fmt(x), fmt(y), fmt(M.Z_PCB), f"distanz. D{fmt(M.BOSS_D)}, M3 prof. 6"
                     + (" (PE)" if i == 1 else "")))
    xb, yb = M.b2e(*M.SUPPORT)
    rows.append(("C1", fmt(xb), fmt(yb), fmt(M.FLOOR + M.SUPPORT_H), f"appoggio D{fmt(M.SUPPORT_D)} per tampone"))
    rows.append(("D1", fmt(M.EARTH_IN[0]), fmt(M.EARTH_IN[1]), fmt(M.FLOOR + M.EARTH_IN_H),
                 f"borchia D{fmt(M.EARTH_IN_D)}, M4 prof. 6 (terra)"))
    for i, (x, y) in enumerate(M.SLOTS, 1):
        rows.append((f"E{i}", fmt(x), fmt(y), fmt(M.FL_T), f"asola {fmt(M.SLOT_W)}x{fmt(M.SLOT_L + M.SLOT_W)} pass."))
    rows.append(("F1", fmt(M.EARTH[0]), fmt(M.EARTH[1]), fmt(M.FL_T), "M6 pass., terra, area D14 nuda"))
    for c in M.CUTOUTS:
        xx = fmt(c.pos) if c.wall == "front" else fmt(M.OX)
        yy = "0" if c.wall == "front" else fmt(c.pos)
        flat = f" piatto {fmt(c.flat)}" if c.flat else ""
        rows.append((c.ref, xx, yy, fmt(c.z), f"D{fmt(c.hole)}{flat}; lam. int. D{fmt(c.spot)}"))
    return rows


def sheet_body(d, asm, masses):
    d.new_sheet(4, "Corpo", "1:1 / 1:2", TOTAL, MAT, FIN, f"{masses['corpo']:.2f} kg")
    b = asm["corpo"][0]
    v = View(d, "top", 42.0, 80.0, 1.0)
    v.draw(b, hidden=True, lw=0.45, hcolor=GREY)
    d.view_label(v.T(85, 0)[0], 281, "VISTA DALL'ALTO", "(scala 1:1)")
    v.dim((0, 180), (170, 180), 187, "h")
    v.dim((-20, 0), (190, 0), -8, "h")
    v.dim((12, 168), (158, 168), 160, "h")
    v.dim((190, 0), (190, 180), 200, "v")
    v.dim((150, 12), (150, 168), 150, "v")
    v.dim((158, 60), (170, 60), 60, "h")
    v.leader((158 - 1.8, 168 - 1.8), 12, 16, "R6 (4x)", 2.2)
    v.leader((170 - 1.5, 1.5), 14, -10, "R5 (4x)", 2.2)
    # etichette fori
    labels = []
    for i, p in enumerate(M.screw_positions(), 1):
        labels.append((f"A{i}", p))
    for i, (bx, by) in enumerate(M.board_holes(), 1):
        labels.append((f"B{i}", M.b2e(bx, by)))
    labels += [("C1", M.b2e(*M.SUPPORT)), ("D1", M.EARTH_IN), ("F1", M.EARTH)]
    labels += [(f"E{i}", p) for i, p in enumerate(M.SLOTS, 1)]
    for lab, (x, y) in labels:
        tx, ty = v.T(x, y)
        d.text(tx + 2.2, ty + 2.2, lab, 2.0, "SansB", BLUE)
    for c in M.CUTOUTS:
        p = (c.pos + 12, 6.5) if c.wall == "front" else (M.OX + 3, c.pos)
        tx, ty = v.T(*p)
        d.text(tx + (0 if c.wall == "front" else 4), ty - (1 if c.wall == "front" else 0), c.ref, 2.2, "SansB", BLUE,
               "center" if c.wall == "front" else "left")
    v.section_line((-24, M.CUTOUTS[2].pos), (194, M.CUTOUTS[2].pos), "A", 90)
    v.section_line((40, -12), (40, 192), "B", 0)

    # viste in scala 1:2 a destra
    k = 0.5
    fv = View(d, "front", 285.0, 250.0, k)
    fv.draw(b, hidden=True, lw=0.4, hcolor=GREY)
    d.view_label(fv.T(85, 0)[0], 283, "VISTA A", "(1:2)")
    fv.dim((0, 0), (0, M.HB), -10, "v")
    fv.dim((190, 0), (190, M.FL_T), 198, "v")
    rv = View(d, "right", 285.0, 196.0, k)
    rv.draw(b, hidden=True, lw=0.4, hcolor=GREY)
    d.view_label(rv.T(90, 0)[0], 236, "VISTA B", "(1:2)")
    sa = View(d, "front", 285.0, 150.0, k)
    sa.section(b.val(), -M.CUTOUTS[2].pos)
    d.view_label(sa.T(85, 0)[0], 186, "SEZIONE A-A", "(1:2)")
    sa.dim((0, M.FLOOR), (0, M.HB), -8, "v")
    sa.dim((12, 0), (12, M.FLOOR), 4, "v")
    sb = View(d, "right", 285.0, 104.0, k)
    sb.section(b.val(), 40.0)
    d.view_label(sb.T(90, 0)[0], 140, "SEZIONE B-B", "(1:2)")
    # tabella fori
    rows = hole_table_body()
    y = 63.0
    half = (len(rows) + 1) // 2
    cols = [("Rif.", 9), ("X", 12), ("Y", 12), ("Z", 9), ("Lavorazione", 57)]
    d.text(20, 66, "TABELLA LAVORAZIONI  (origine X0 Y0: spigolo esterno del corpo; Z dalla base)", 2.6, "SansB")
    d.table(20, y, cols, rows[:half], 1.8, 2.85)
    d.table(20 + 103, y, cols, rows[half:], 1.8, 2.85)
    d.paragraph(262, 92, "Planarità faccia guarnizione 0,05; Ra 1,6 sulle facce di tenuta (piano superiore, "
                "lamature esterne dei connettori). Spigoli vivi interni R0,3 max, esterni smussati 0,5x45. "
                "Filetti ISO 965-6H. Mascherare filetti, piano di tenuta, lamature e punti di terra prima "
                "della verniciatura.", 145, 1.9)


# ====================================================================== 5 - coperchio
def sheet_lid(d, asm, masses):
    d.new_sheet(5, "Coperchio", "1:1", TOTAL, MAT, FIN, f"{masses['coperchio']:.2f} kg")
    lid = asm["coperchio"][0]
    v = View(d, "top", 30.0, 80.0, 1.0)
    v.draw(lid, hidden=False, lw=0.45)
    d.view_label(v.T(85, 0)[0], 281, "VISTA DALL'ALTO (marcature)", "(scala 1:1)")
    v.dim((0, 180), (170, 180), 187, "h")
    v.dim((170, 0), (170, 180), 180, "v")
    L = M.led_xy()
    ref = L["D5"]
    v.dim((0, ref[1]), ref, ref[1] + 8 if False else 152, "h", text=fmt(ref[0]))
    v.dim((ref[0], 0), ref, 8, "v", text=fmt(ref[1]))
    v.dim(L["D5"], L["D13"], 150 - 4, "h", text=f"4x6 = {fmt(L['D13'][0] - L['D5'][0])}", h=2.2)
    v.dim((0, L["D4"][1]), L["D4"], 63 + 0, "h", text=fmt(L["D4"][0]))
    v.dim((L["D4"][0], 0), L["D4"], 58, "v", text=fmt(L["D4"][1]))
    for r, (x, y) in L.items():
        tx, ty = v.T(x, y)
        d.text(tx + 1.0, ty + 3.0, M.LED_LABEL[r], 2.2, "SansB", BLUE, angle=90 if r != "D4" else 0)
    v.leader(L["D11"], -26, -22, f"6x D{fmt(M.LP_HOLE)} H11", 2.2)
    d.rect(*v.T(90, 25), *v.T(160, 55), 0.25, BLUE)
    d.text(*v.T(125, 39), "TARGA DATI (pos. 20)", 2.2, "SansB", BLUE, "center")
    d.text(*v.T(125, 33), "70 x 30, adesiva", 1.8, "Sans", BLUE, "center")
    d.text(*v.T(85, 12), "HW-AUD  -  24 VDC  -  IP67", 2.5, "SansB", BLUE, "center")
    d.text(*v.T(156, 120), "X2 / X3 \u25b6", 2.2, "SansB", BLUE, "center", 0)
    d.text(*v.T(40, 18), "X1 \u25bc", 2.2, "SansB", BLUE, "center")
    v.leader(M.screw_positions()[0], 18, -12, f"16x D{fmt(M.SCREW_CLR)} passante", 2.2)

    u = View(d, "bottom", 222.0, 260.0, 1.0)
    u.draw(lid, hidden=False, lw=0.45)
    d.view_label(u.T(85, 0)[0], 281, "VISTA DAL BASSO (cava guarnizione)", "(scala 1:1)")
    g = M.GROOVE_OFF
    u.dim((0, -60), (g, -60), -60, "h")
    u.dim((170, 0), (170, -180), 178, "v")
    u.leader((g + M.GROOVE_W / 2, -100), 24, -8, f"cava {fmt(M.GROOVE_W)} x {fmt(M.GROOVE_D)} (dettaglio Z, foglio 6)", 2.2)
    for cx, cy, lx, ly, screws in M.lp_pockets():
        u.leader((cx + lx / 2, -(cy - ly / 2)), 18, -10, f"tasca {fmt(lx)}x{fmt(ly)} prof. {fmt(M.HL - M.LP_WEB)}, R3", 2.0)
        for sx, sy in screws:
            u.center_mark((sx, -sy), 1.25)
    p0 = M.lp_pockets()[0][4][0]
    u.leader((p0[0], -p0[1]), -16, 12, "4x M3 prof. 4", 2.0)
    d.paragraph(20, 62, "Marcature (blu) incise al laser sulla verniciatura, altezza caratteri 3,5 mm. Simbolo "
                "di terra IEC 60417-5019 sulla flangia del corpo accanto a F1. Facce di tenuta (fondo cava e "
                "piano inferiore) non verniciate, Ra 1,6, planarità 0,05. Fori light pipe senza bave: la "
                "tenuta è sulla flangia del light pipe (guarnizione pos. 14) premuta contro il velo da 2,5 mm.",
                200, 2.0)


# ====================================================================== 6 - sezioni e dettagli
def sheet_details(d, asm):
    d.new_sheet(6, "Sezioni e dettagli", "indicate", TOTAL, "-", "-", "-")
    inner = comp_all(["corpo", "coperchio", "pcb", "componenti", "viti_scheda", "light_pipe", "X2", "viti_coperchio"],
                     asm)
    yA = M.CUTOUTS[2].pos
    sv = View(d, "front", 45.0, 215.0, 1.0)
    sv.section(cq.Compound.makeCompound([asm["corpo"][0].val(), asm["coperchio"][0].val()]), -yA)
    rest = comp_all(["pcb", "componenti", "X2", "viti_scheda"], asm)
    sv.section(rest, -yA, lw=0.3, color=GREY, hatch_step=1.2)
    _ = inner
    d.view_label(sv.T(85, 0)[0], 280, f"SEZIONE D-D ASSIEME (Y = {fmt(yA)})", "(scala 1:1)")
    sv.dim((0, 0), (0, M.FLOOR), -8, "v", h=2.2)
    sv.dim((5, M.FLOOR), (5, M.Z_PCB), -16, "v", h=2.2)
    sv.dim((5, M.Z_PCB), (5, M.HB), -26, "v", h=2.2)
    sv.dim((170, M.HB), (170, M.HB + M.HL), 178, "v", h=2.2)
    sv.dim((170, 0), (170, M.Z_CONN), 186, "v", h=2.2)
    zt = M.Z_TOP_PCB + max(M.HEIGHT.values())
    d.line(*sv.T(12, zt), *sv.T(158, zt), 0.18, RED, [2, 1])
    d.text(*sv.T(14, zt + 1), f"ingombro max componenti Z {fmt(zt, 1)} (C1/C2/C9 Y2)", 2.0, color=RED)

    # dettaglio Z: cava guarnizione (5:1)
    k = 5.0
    zv = View(d, "right", 300.0, 175.0, k, u0=-2.0, v0=M.HB - 8.0)
    zv.clip = (300, 175, 300 + 20 * k, 175 + 18 * k)
    zv.section(cq.Compound.makeCompound([asm["corpo"][0].val(), asm["coperchio"][0].val()]), 85.0, hatch_step=1.5)
    g = M.GROOVE_OFF
    cx, cy = zv.T(g, M.HB + M.GROOVE_D / 2)
    d.c.saveState()
    d.stroke(BLUE, 0.35)
    d.c.setFillColorRGB(0.75, 0.82, 1.0)
    d.c.ellipse(cx - 1.62 * k, cy - M.GROOVE_D / 2 * k, cx + 1.62 * k, cy + M.GROOVE_D / 2 * k, stroke=1, fill=1)
    d.c.restoreState()
    cx2, cy2 = zv.T(g, M.HB + M.GROOVE_D - M.CORD_D / 2)
    d.circle(cx2, cy2, M.CORD_D / 2 * k, 0.25, BLUE, dash=[1.2, 0.8])
    d.rect(300, 175, 300 + 20 * k, 175 + 18 * k, 0.25, GREY)
    d.view_label(350, 280, "DETTAGLIO Z (5:1)", "cava guarnizione, sezione X = 85")
    zv.dim((g - M.GROOVE_W / 2, M.HB + M.GROOVE_D), (g + M.GROOVE_W / 2, M.HB + M.GROOVE_D), M.HB + 6.5, "h", h=2.2)
    zv.dim((g + M.GROOVE_W / 2, M.HB), (g + M.GROOVE_W / 2, M.HB + M.GROOVE_D), 15.5, "v", h=2.2)
    zv.dim((0, M.HB - 4), (g, M.HB - 4), M.HB - 4, "h", h=2.2)
    zv.dim((0, M.HB - 6.5), (M.SCREW_OFF, M.HB - 6.5), M.HB - 6.5, "h", h=2.2)
    zv.leader((g + 0.6, M.HB + 0.5), -6, -52, f"cordone D{fmt(M.CORD_D)} VMQ", 2.2, BLUE,
              lines=["tratteggio: indeformato", f"compressione {fmt(C.GASKET['compressione_pct'], 0)} %",
                     f"riempimento {fmt(C.GASKET['riempimento_pct'], 0)} %"])

    # dettaglio light pipe (2:1)
    k = 2.0
    L = M.led_xy()
    yl = L["D5"][1]
    lv = View(d, "front", 30.0, 105.0, k, u0=20.0, v0=10.0)
    lv.clip = (30, 105, 30 + 62 * k, 105 + 48 * k)
    lv.section(cq.Compound.makeCompound([asm["corpo"][0].val(), asm["coperchio"][0].val()]), -yl)
    lv.section(comp_all(["pcb", "componenti", "light_pipe"], asm), -yl, lw=0.3, color=GREY, hatch_step=1.0)
    d.rect(30, 105, 30 + 62 * k, 105 + 48 * k, 0.25, GREY)
    d.view_label(30 + 31 * k, 206, "DETTAGLIO LIGHT PIPE (2:1)", f"sezione Y = {fmt(yl)}")
    zled = M.Z_TOP_PCB + M.HEIGHT["LED0805"]
    lv.dim((L["D5"][0], zled), (L["D5"][0], zled + 0.5), 31.0, "v", text="0,5", h=2.0)
    lv.dim((L["D13"][0], M.HB + M.HL - M.LP_WEB), (L["D13"][0], M.HB + M.HL), 68.0, "v", h=2.0)
    lv.leader((L["D12"][0] + 4, M.HB + M.HL - M.LP_WEB - 2.0), 40, -16, "flangia + guarnizione 14", 2.0,
              lines=["piastrina 15, 2x M3"])

    # dettaglio fissaggio scheda MH1 (2:1)
    xm, ym = M.b2e(*M.board_holes()[0])
    fvv = View(d, "right", 190.0, 105.0, k, u0=ym - 14.0, v0=0.0)
    fvv.clip = (190, 105, 190 + 28 * k, 105 + 24 * k)
    fvv.section(asm["corpo"][0].val(), xm)
    fvv.section(comp_all(["pcb", "viti_scheda"], asm), xm, lw=0.3, color=GREY, hatch_step=1.0)
    d.rect(190, 105, 190 + 28 * k, 105 + 24 * k, 0.25, GREY)
    d.view_label(190 + 14 * k, 206, "DETTAGLIO MH1 (2:1)", "fissaggio scheda e PE")
    fvv.dim((ym - 3.5, 5), (ym + 3.5, 5), 3.0, "h", h=2.0)
    fvv.dim((ym + 9, M.FLOOR), (ym + 9, M.Z_PCB), ym + 9, "v", h=2.0)

    # forature sul pannello (1:1, viste dall'esterno)
    x = 40.0
    d.text(20, 92, "FORATURE CONNETTORI (1:1, viste dall'esterno; lamatura interna tratteggiata)", 3.0, "SansB")
    for c in M.CUTOUTS:
        cx, cy = x, 58.0
        d.circle(cx, cy, c.spot / 2, 0.25, GREY, dash=[1.6, 0.9])
        if c.flat:
            r = c.hole / 2
            a = math.acos(c.flat / r)
            pts = [(cx + r * math.cos(t), cy + r * math.sin(t))
                   for t in [math.pi / 2 + a + i * (2 * math.pi - 2 * a) / 60 for i in range(61)]]
            d.poly(pts + [pts[0]], 0.5)
            d.text(cx + r + 3, cy + c.flat - 1, f"piatto {fmt(c.flat)} dall'asse", 1.9)
        else:
            d.circle(cx, cy, c.hole / 2, 0.5)
        d.line(cx - c.spot / 2 - 2, cy, cx + c.spot / 2 + 2, cy, 0.18, BLACK, [6, 1, 1, 1])
        d.line(cx, cy - c.spot / 2 - 2, cx, cy + c.spot / 2 + 2, 0.18, BLACK, [6, 1, 1, 1])
        d.text(cx, cy - c.spot / 2 - 7, f"{c.ref}: D{fmt(c.hole)}", 2.3, "SansB", align="center")
        d.text(cx, cy - c.spot / 2 - 11, f"lamatura D{fmt(c.spot)}, parete {fmt(M.WALL - M.SPOT_DEPTH)}", 1.9,
               align="center")
        d.text(cx, cy + c.spot / 2 + 3, c.desc, 1.9, align="center")
        x += 52.0
    d.paragraph(256, 148, "Le lamature interne (eseguite con utensile per lamatura posteriore attraverso il foro) "
                "riducono la parete a 6 mm, compatibile con la lunghezza del filetto M16x1,5 dei connettori "
                "M12 a montaggio frontale. La tenuta è sull'O-ring del connettore contro la faccia esterna "
                "(Ra 1,6, non verniciata). Verificare la foratura con il disegno del connettore scelto.",
                150, 2.0)


# ====================================================================== 7 - note tecniche
def sheet_notes(d, chk, masses):
    d.new_sheet(7, "Note tecniche, norme e verifiche", "-", TOTAL, "-", "-", "-")
    col = [(20, 280), (152, 280), (284, 280)]
    blocks = [
        ("1. GRADO DI PROTEZIONE IP67 (EN 60529)", [
            "IP6X: totalmente protetto contro la polvere. IPX7: immersione temporanea, fondo a 1 m e "
            "sommità ad almeno 0,15 m sotto il pelo dell'acqua, 30 min.",
            "Tenuta coperchio: cordone in silicone D2,5 in cava chiusa 3,4 x 1,85 (compressione "
            f"{fmt(C.GASKET['compressione_pct'], 0)} %, riempimento {fmt(C.GASKET['riempimento_pct'], 0)} %), "
            "battuta metallo su metallo: la compressione non dipende dal serraggio.",
            "16 viti M4 fuori dalla guarnizione, passo max 42,75 mm, fori ciechi: nessun percorso di "
            "infiltrazione attraverso le filettature.",
            "Connettori M12 e USB con O-ring sulla faccia esterna; IP67 garantito anche a connettore "
            "scollegato solo con i tappi (pos. 19) e il tappo a vite di X3.",
            "Light pipe: tenuta con guarnizione piatta sotto la flangia, premuta dalla piastrina.",
            "Valvola a membrana ePTFE: compensa la pressione nei cicli termici e in quota, evita il "
            "'pompaggio' di umidità attraverso la guarnizione e la condensa interna.",
        ]),
        ("2. NORME DI RIFERIMENTO", [
            "EN 60529 - gradi di protezione IP.",
            "EN 50155 - apparecchiature elettroniche ferroviarie (OT4, classe di rivestimento PC2).",
            "EN 61373 - urti e vibrazioni, categoria 1 classe B (montaggio in cassa).",
            "EN 50124-1 - coordinamento dell'isolamento (distanze verso l'involucro).",
            "EN 50153 - collegamento equipotenziale di protezione del contenitore.",
            "EN 45545-2 - comportamento al fuoco di guarnizioni, light pipe, targa (requisiti R22/R23/R24 "
            "secondo la categoria del veicolo).",
            "EN 50125-1 - condizioni ambientali; EN 60068-2-52 nebbia salina per la finitura.",
            "ISO 128, ISO 129-1, ISO 5456-2, ISO 7200, ISO 2768-mK, ISO 1302.",
        ]),
        ("3. MATERIALI E FINITURE", [
            "Corpo e coperchio: EN AW-6082 T6 fresati dal pieno.",
            "Conversione chimica al Cr(III) (conduttiva, RoHS) su tutte le superfici, poi verniciatura a "
            "polvere poliestere RAL 7035, 60-80 um, solo sulle superfici esterne.",
            "Da mascherare (rimangono conduttive): piano di tenuta, fondo della cava, lamature esterne dei "
            "connettori, punti di terra F1 e D1, interno del contenitore, filettature.",
            "Viteria in acciaio inox A4 (A2 all'interno), frenafiletti medio.",
        ]),
        ("4. COPPIE DI SERRAGGIO", [
            "M4 coperchio (A4 in Al): 2,2 Nm, sequenza incrociata, 2 passate.",
            "M3 scheda: 0,8 Nm.  M6 terra esterna: 5 Nm.",
            "Dadi M16x1,5 dei connettori e valvola: secondo il costruttore.",
        ]),
        ("5. VERIFICHE DI PROGETTO (calcolate dal modello)", None),
        ("6. PROVE DI QUALIFICA PROPOSTE", [
            "IP6X: EN 60529 par. 13.4, categoria 1 (cautelativa), camera a polvere di talco, 8 h, "
            "depressione 2 kPa.",
            "IPX7: EN 60529 par. 14.2.7, 30 min, fondo a 1 m, dopo 10 cicli termici -40/+70 C.",
            "Prova di produzione: decadimento di pressione 20 kPa, 60 s, perdita max 0,5 kPa "
            "(valvola tappata).",
            "Vibrazioni e urti EN 61373 cat. 1 B, poi ripetizione della prova IPX7.",
            "Continuità PE (corpo - coperchio - MH1 - punto F1) <= 0,1 ohm, 10 A.",
            "Rigidità dielettrica e resistenza di isolamento secondo EN 50155 par. 13.4.9 / 13.4.10.",
        ]),
        ("7. PUNTI APERTI", [
            "Codici costruttore di X1, X2, X3, valvola e light pipe: da scegliere tra i prodotti con "
            "certificazione EN 45545-2 e IP67/IP68; adattare le forature.",
            "Altezze componenti stimate: verificare con i modelli 3D dei costruttori (import STEP in Altium).",
            "Frequenza propria della scheda: stima analitica, da confermare con la prova EN 61373.",
        ]),
    ]
    ci, y = 0, 280
    for title, lines in blocks:
        x = col[ci][0]
        need = 10 + (len(lines) * 9 if lines else 70)
        if y - need < (62 if ci == 2 else 15):
            ci += 1
            x, y = col[ci][0], 280
        d.text(x, y, title, 2.8, "SansB")
        y -= 6
        if lines is None:
            rows = [(a, b_, c_) for a, b_, c_ in chk["table"]]
            y = d.table(x, y + 3, [("Verifica", 52), ("Valore", 30), ("Esito", 44)], rows, 1.9, 4.0) - 6
            continue
        for ln in lines:
            y = d.paragraph(x + 3, y, ln, 120, 2.05)
            d.text(x, y + 2.05 * 1.55 + 0.6 + 0 if False else y + 3.8, "", 2)
            y -= 1.2
        y -= 4


def main():
    os.makedirs(OUT, exist_ok=True)
    M.export_step(OUT, BASE)
    asm = M.assembly()
    asm_x = M.assembly(explode=70.0)
    chk = C.checks()
    masses = C.masses()
    for k, v in chk.items():
        if k != "table":
            print(f"{k}: {v}")
    for r in chk["table"]:
        print("  ", " | ".join(r))
    meta = dict(project=D.PROJECT, docno="HW-AUD-003", rev=D.REV, date="2026-12-02",
                title=f"{D.PROJECT} - contenitore IP67", subject="Tavole meccaniche contenitore IP67")
    d = Drawing(os.path.join(OUT, f"{BASE}_MECC.pdf"), meta)
    sheet_overview(d, asm, masses)
    sheet_exploded(d, asm_x, masses)
    sheet_interior(d, asm, chk)
    sheet_body(d, asm, masses)
    sheet_lid(d, asm, masses)
    sheet_details(d, asm)
    sheet_notes(d, chk, masses)
    d.save()
    print("masse:", masses)


if __name__ == "__main__":
    main()
