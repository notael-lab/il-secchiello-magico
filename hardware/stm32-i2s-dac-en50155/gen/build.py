"""Genera: schema EAGLE XML (per Altium), anteprima PDF, BOM CSV, netlist.
Uso:  python3 build.py   (output nella cartella superiore)"""
import csv
import os
import re
import sys
from collections import defaultdict

import design as D
from eagle import export
from pdf import Pdf, W, H, C_NOTE, C_SYM

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "STM32_I2S_DAC_EN50155"


def nat(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref)
    return (m.group(1), int(m.group(2)))


def check():
    errors, warn = [], []
    refs = defaultdict(int)
    nets = defaultdict(list)
    for p in D.all_parts():
        refs[p.ref] += 1
        names = {pin.name for pin in p.sym.pins}
        for k, n in p.nets.items():
            if k not in names:
                errors.append(f"{p.ref}: pin '{k}' inesistente")
            nets[n].append(f"{p.ref}.{k}")
        for pin in p.sym.pins:
            if pin.direction == "pwr" and pin.name not in p.nets:
                errors.append(f"{p.ref}: pin di alimentazione {pin.name} scollegato")
    errors += [f"designatore duplicato {r}" for r, c in refs.items() if c > 1]
    for n, conns in nets.items():
        if len(conns) < 2:
            errors.append(f"net {n} con un solo collegamento: {conns}")
    # vicinanza grafica: due punti di connessione/etichette coincidenti su net diverse
    for sh in D.SHEETS:
        seen = {}
        for p in sh.parts:
            for pin in p.sym.pins:
                for pt in (p.pin_abs(pin),):
                    key = (round(pt[0], 2), round(pt[1], 2))
                    if key in seen:
                        errors.append(f"foglio {sh.number}: punto {key} condiviso da {seen[key]} e {p.ref}.{pin.name}")
                    seen[key] = f"{p.ref}.{pin.name}"
    return errors, warn, nets


def bom_rows():
    groups = defaultdict(list)
    for p in D.all_parts():
        key = (p.value, p.pkg, p.attrs.get("MPN", ""), p.attrs.get("Costruttore", ""),
               p.attrs.get("Descrizione", ""))
        groups[key].append(p.ref)
    rows = []
    for (val, pkg, mpn, man, desc), refs in groups.items():
        refs.sort(key=nat)
        rows.append([", ".join(refs), len(refs), val, pkg, man, mpn, desc])
    rows.sort(key=lambda r: nat(r[0].split(",")[0]))
    return rows


def block_diagram(pdf):
    c = pdf.c
    def box(x, y, w, h, title, sub=(), fill=(0.93, 0.95, 1.0)):
        pdf.rect(x, y, x + w, y + h, 0.4, (0.3, 0.3, 0.5), fill)
        pdf.text(x + w / 2, y + h - 5, title, 2.6, "SansB", align="center")
        for i, s in enumerate(sub):
            pdf.text(x + w / 2, y + h - 10 - 4 * i, s, 2.0, align="center")
    def arrow(x1, y1, x2, y2, label=""):
        pdf.line(x1, y1, x2, y2, 0.5, (0.2, 0.2, 0.2))
        import math
        a = math.atan2(y2 - y1, x2 - x1)
        for s in (2.6, -2.6):
            pdf.line(x2, y2, x2 - 3 * math.cos(a + s / 6), y2 - 3 * math.sin(a + s / 6), 0.5, (0.2, 0.2, 0.2))
        if label and x1 == x2:
            pdf.text(x1 + 1.5, (y1 + y2) / 2, label, 1.8, "SansB", C_NOTE)
        elif label:
            pdf.text((x1 + x2) / 2 + 2, (y1 + y2) / 2 + 1.5, label, 1.8, "SansB", C_NOTE, "left")
    y = 205
    box(16, y, 42, 34, "Batteria veicolo", ("24 VDC nominali", "16.8...30 V continuo", "J1; PE su MH1"), (1, 0.94, 0.9))
    box(72, y, 56, 34, "Protezioni + filtro", ("fusibile, TVS 33 V bidir.", "anti-inversione Schottky", "CMC + X/Y cap, hold-up 10 ms"), (1, 0.94, 0.9))
    box(142, y, 50, 34, "DC/DC isolato", ("TRACO TEN 8-2411WI", "9-36 V -> 5 V 1.6 A", "EN 50155"), (1, 0.94, 0.9))
    box(206, y, 46, 34, "LDO 3.3 V x2", ("TLV75533 digitale", "TLV75533 analogico", "+ ferrite"))
    box(206, y - 62, 46, 40, "STM32F103RCT6", ("Cortex-M3 72 MHz", "I2S2 master + MCLK", "USB FS, ADC, IWDG"), (0.9, 1, 0.92))
    box(272, y - 62, 50, 40, "DAC PCM5102A-Q1", ("I2S 32 bit / 384 kHz", "2.1 Vrms DirectPath", "-40...+125 C"), (0.9, 1, 0.92))
    box(338, y - 62, 50, 40, "Uscita linea", ("filtro RC 470R/2n2", "ESD + morsettiera J3", "-> amplificatore PA"))
    box(130, y - 62, 56, 40, "USB 2.0 FS", ("USB-B J4, USBLC6 ESD", "CMC + 22 ohm", "porta manutenzione PC"))
    box(206, y - 110, 46, 32, "LED diagnostica", ("PWR IN, 3V3, RUN,", "ERR, AUDIO, USB"))
    box(130, y - 110, 56, 32, "Debug SWD", ("Header 2x5 1.27 mm", "programmazione"))
    arrow(58, y + 17, 72, y + 17)
    arrow(128, y + 17, 142, y + 17)
    arrow(192, y + 17, 206, y + 17, "+5V")
    arrow(229, y, 229, y - 22, "+3V3")
    arrow(252, y + 10, 297, y + 10)
    arrow(297, y + 10, 297, y - 22, "+3V3A")
    arrow(252, y - 42, 272, y - 42, "I2S")
    arrow(322, y - 42, 338, y - 42)
    arrow(186, y - 42, 206, y - 42, "D+/D-")
    arrow(229, y - 62, 229, y - 78)
    arrow(186, y - 94, 206, y - 72, "SWD")
    # barriera di isolamento
    pdf.line(198, y + 44, 198, y - 120, 0.6, (0.8, 0.1, 0.1), dash=[3, 2])
    pdf.text(196, y + 40, "lato primario (veicolo)", 2.0, "SansB", (0.8, 0.1, 0.1), "right")
    pdf.text(200, y + 40, "lato secondario isolato (logica)", 2.0, "SansB", (0.8, 0.1, 0.1))


def main():
    errors, warn, nets = check()
    for e in errors:
        print("ERRORE:", e)
    if errors:
        sys.exit(1)

    meta = dict(project=D.PROJECT, docno=D.DOCNO, rev=D.REV, date=D.DATE,
                title=f"{D.PROJECT} - schema elettrico", subject="Anteprima schema elettrico")
    export(D.SHEETS, D.PACKAGES, os.path.join(OUT, f"{BASE}.sch"), meta["title"])

    rows = bom_rows()
    with open(os.path.join(OUT, f"{BASE}_BOM.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["Designatori", "Q.ta", "Valore", "Footprint", "Costruttore", "MPN", "Descrizione"])
        w.writerows(rows)
    with open(os.path.join(OUT, f"{BASE}_netlist.txt"), "w", encoding="utf-8") as fh:
        for n in sorted(nets):
            fh.write(f"{n}: {' '.join(sorted(nets[n], key=lambda s: nat(s.split('.')[0])))}\n")

    n_sheets = len(D.SHEETS)
    bom_chunks = [rows[i:i + 60] for i in range(0, len(rows), 60)]
    pages = 1 + n_sheets + 2 + len(bom_chunks)
    pdf = Pdf(os.path.join(OUT, f"{BASE}.pdf"), meta)

    # pagina 1: copertina
    pdf.frame("Copertina, schema a blocchi, indice", 1, pages)
    pdf.text(16, H - 24, "Scheda audio I2S per applicazioni ferroviarie (EN 50155)", 6.0, "SansB")
    pdf.text(16, H - 33, "STM32F103RCT6  +  DAC PCM5102A-Q1  +  alimentazione 24 VDC isolata  +  USB  +  LED di diagnostica", 3.2)
    block_diagram(pdf)
    yy = 70
    pdf.text(16, yy + 8, "Indice fogli", 3.0, "SansB", C_NOTE)
    idx = [("1", "Copertina, schema a blocchi, indice")] + \
          [(str(i + 2), s.title) for i, s in enumerate(D.SHEETS)] + \
          [(str(n_sheets + 2), "Note EN 50155 e scelte progettuali"),
           (str(n_sheets + 3), "Assegnazione pin MCU e import in Altium")] + \
          [(str(n_sheets + 4 + i), "Distinta materiali (BOM)") for i in range(len(bom_chunks))]
    for i, (n, t) in enumerate(idx):
        pdf.text(18, yy + 2 - 4 * i, f"{n}.", 2.2, "SansB")
        pdf.text(26, yy + 2 - 4 * i, t, 2.2)
    pdf.text(130, yy + 8, "Avvertenza sul microcontrollore", 3.0, "SansB", (0.8, 0.1, 0.1))
    warn_txt = ["La linea STM32F101 (Access line) NON integra né la periferica I2S né l'USB device:",
                "con un F101 non è possibile pilotare il DAC in I2S hardware né collegarsi al PC in USB nativo.",
                "Lo schema usa quindi lo STM32F103RCT6 (Performance line, high-density): stesso package LQFP64",
                "e stesso pin-out dello STM32F101RC, quindi la scheda resta compatibile pin a pin.",
                "Il simbolo riporta anche le funzioni alternative usate (I2S2, USB, SWD)."]
    for i, t in enumerate(warn_txt):
        pdf.text(132, yy + 2 - 4 * i, t, 2.1)
    pdf.c.showPage()

    for i, sh in enumerate(D.SHEETS):
        pdf.sheet(sh, i + 2, pages)

    en = [
        ("Riferimenti normativi", [
            "EN 50155 Applicazioni ferroviarie - Apparecchiature elettroniche",
            "EN 50121-3-2 Compatibilità elettromagnetica (EMC) apparati",
            "EN 61373 Urti e vibrazioni (cat. 1 classe A/B, cassa veicolo)",
            "EN 45545-2 Comportamento al fuoco dei materiali",
            "EN 50124-1 Coordinamento dell'isolamento",
            "EN 50657 Software per applicazioni su materiale rotabile",
        ]),
        ("Alimentazione (Un = 24 VDC da batteria)", [
            "Campo continuo 0.7...1.25 Un = 16.8...30 V: coperto dal DC/DC 9...36 V",
            "Fluttuazioni: 0.6 Un per 100 ms (14.4 V), 1.4 Un per 1 s (33.6 V)",
            "TVS SMCJ33CA: non conduce a 33.6 V, limita surge e transitori",
            "Interruzioni classe S2 (10 ms): hold-up 2 x 220 uF dopo il diodo",
            "  t = C (V1^2 - V2^2) / 2P = 440u (15.9^2 - 9^2) / 5 W = 15 ms",
            "  (caso peggiore a 0.7 Un: V1 = 16.8 V - 0.9 V diodo, V2 = 9 V",
            "   minimo DC/DC, P in = 2.5 W stimata; a Un = 24 V: circa 40 ms)",
            "Inversione di polarità: diodo serie D1, TVS bidirezionale non conduce",
            "Fusibile 1 A ritardato a monte di tutto (corrente max ~0.6 A a 14 V)",
            "!Verificare: inrush dei condensatori di hold-up all'accensione",
        ]),
        ("Isolamento e masse", [
            "DC/DC TEN 8-2411WI isolato: la logica è separata dalla batteria",
            "PE (cassa) solo dal foro MH1, tramite C1/C2 (Y2) e R1//C9",
            "!Verificare compatibilità dei Y-cap con la prova di rigidità dielettrica",
            "Distanze in aria / superficiali primario-secondario secondo EN 50124-1",
            "Porta USB riferita alla massa logica (già isolata dal veicolo);",
            "  opzione ADuM3160 se serve isolare anche il PC di manutenzione",
        ]),
        None,
        ("Temperatura e affidabilità", [
            "Classe di temperatura di esercizio obiettivo: OT4 (-40...+70 C)",
            "Tutti i componenti attivi: -40...+85 C o superiore",
            "  PCM5102A-Q1 -40...+125 C, TLV75533 -40...+125 C",
            "  STM32F103RCT6 -40...+85 C (RCT7 -40...+105 C se serve margine)",
            "Elettrolitici: serie -40...+105 C lunga vita, calcolo vita per classe L",
            "Ceramici X7R/C0G; nessun condensatore al tantalio",
            "Classe di rivestimento PCB: PC2 (conformal coating) consigliata",
        ]),
        ("EMC, urti e vibrazioni", [
            "Filtro di modo comune L1 + X/Y cap all'ingresso alimentazione",
            "Protezione ESD su USB (USBLC6-2SC6) e su uscita audio (PESD5V0S1BA)",
            "Terminazione serie 33 ohm sul bus I2S (fronti più lenti, meno EMI)",
            "Connettori innestabili con vite/blocco (Phoenix), USB-B THT robusto",
            "Elettrolitici e componenti pesanti incollati (staking) per EN 61373",
        ]),
        ("Diagnostica", [
            "D4 PWR IN (lato primario), D5 3V3 OK: presenza alimentazioni",
            "RUN verde: heartbeat firmware; ERR rosso: guasto / reset da watchdog",
            "AUDIO giallo: stream I2S attivo; USB blu: enumerazione col PC",
            "VMON_5V su PA0 (ADC): misura del rail 5 V e soglie di allarme",
            "Sensore di temperatura interno MCU (ADC canale 16) per log termico",
            "Test point TP1...TP6 per collaudo in produzione",
        ]),
    ]
    pdf.text_page("Note EN 50155 e scelte progettuali", n_sheets + 2, pages, en)

    pin_map = [
        ("Assegnazione pin STM32F103RCT6 (LQFP64)", [
            "PB12  (33)  I2S2_WS    -> I2S_LRCK  -> R32 -> DAC LRCK",
            "PB13  (34)  I2S2_CK    -> I2S_BCK   -> R31 -> DAC BCK",
            "PB15  (36)  I2S2_SD    -> I2S_DATA  -> R33 -> DAC DIN",
            "PC6   (37)  I2S2_MCK   -> I2S_MCK   -> R30 -> DAC SCK (256 fs)",
            "PC10  (51)  GPIO out   -> DAC_XSMT  (0 = mute, pull-down R35)",
            "PA11  (44)  USB_DM     -> R40 22 ohm -> L2 -> J4 D-",
            "PA12  (45)  USB_DP     -> R41 22 ohm -> L2 -> J4 D+",
            "PC8   (39)  GPIO out   -> R42 1k5 pull-up D+ (soft-connect)",
            "PC9   (40)  GPIO in FT -> rilevamento VBUS (22k/33k)",
            "PA0   (14)  ADC_IN0    -> VMON_5V (partitore 10k/10k)",
            "PB0   (26)  GPIO out   -> LED RUN verde",
            "PB1   (27)  GPIO out   -> LED ERR rosso",
            "PC4   (24)  GPIO out   -> LED AUDIO giallo",
            "PC5   (25)  GPIO out   -> LED USB blu",
            "PA13/PA14 (46/49) SWDIO/SWCLK, PB3 (55) SWO -> J2",
            "PD0/PD1 (5/6) quarzo 8 MHz; BOOT0 (60) e PB2/BOOT1 (28) a GND",
            "Pin non usati: marcati con X, configurare come analog input",
        ]),
        ("Clock (firmware)", [
            "HSE 8 MHz -> PLL x9 = 72 MHz SYSCLK; USB 48 MHz = 72 / 1.5",
            "I2S2 da SYSCLK, MCKOE = 1: errore fs < 0.1 % a 48 kHz",
            "Per fs esatta 44.1/48 kHz: R34 montata + R30 tolta -> PLL del DAC su BCK",
        ]),
        None,
        ("Import in Altium Designer", [
            "!File > Import Wizard > EAGLE Projects and Design Files",
            f"Selezionare {BASE}.sch (formato EAGLE XML 9.x, 4 fogli)",
            "Il wizard crea progetto, fogli .SchDoc e librerie (SchLib / PcbLib)",
            "!Project > Project Options > Options > Net Identifier Scope = Global",
            "  (le connessioni tra fogli sono fatte con etichette di net omonime)",
            "Parametri importati per ogni componente: MPN, COSTRUTTORE, DESCRIZIONE",
            "Footprint generati in modo preliminare: sostituirli con quelli validati",
            "Eseguire Project > Validate PCB Project e confrontare con la netlist",
            f"di riferimento {BASE}_netlist.txt",
        ]),
        ("Da verificare prima del layout", [
            "Pin-out e logica ON/OFF del TEN 8-2411WI sul datasheet TRACO",
            "Pin-out del connettore USB-B e della CMC USB sul datasheet Würth",
            "Codici L1 (CMC ingresso) e Y1 (quarzo) da scegliere: vedi BOM",
            "Prove di tipo EN 50155 (alimentazione, isolamento, EMC, climatiche)",
        ]),
    ]
    pdf.text_page("Assegnazione pin MCU e import in Altium", n_sheets + 3, pages, pin_map)

    for i, chunk in enumerate(bom_chunks):
        pdf.table_page(f"Distinta materiali (BOM) {i + 1}/{len(bom_chunks)}", n_sheets + 4 + i, pages,
                       ["Designatori", "Q.tà", "Valore", "Footprint", "Costruttore", "MPN", "Descrizione"],
                       chunk, [72, 10, 24, 28, 32, 72, 150], size=1.7)
    pdf.save()
    print(f"OK: {len(D.all_parts())} componenti, {len(nets)} net, {pages} pagine -> {OUT}")


if __name__ == "__main__":
    main()
