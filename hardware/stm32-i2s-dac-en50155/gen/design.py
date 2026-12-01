"""Progetto: STM32F103 + DAC I2S PCM5102A-Q1, alimentazione EN 50155 24 VDC, USB, LED diagnostica."""
from model import (G, g, Part, Sheet, sym_two_pin, sym_box, sym_testpoint, sym_crystal4,
                   sym_cmc, sym_mh, build_packages)

PROJECT = "STM32 I2S AUDIO DAC - EN 50155"
DOCNO = "HW-AUD-001"
REV = "A (bozza)"
DATE = "2026-11-30"

# ------------------------------------------------------------------ simboli
S = {k: sym_two_pin(k, k) for k in ("R", "C", "CP", "FB", "FUSE", "D", "SCHOTTKY", "LED",
                                    "TVSU", "TVSB")}
S["TP"] = sym_testpoint("TP")
S["XTAL4"] = sym_crystal4("XTAL4")
S["CMC"] = sym_cmc("CMC")
S["MH"] = sym_mh("MH")

P_, IO, I, O, PW, NC_ = "pas", "io", "in", "out", "pwr", "nc"

S["STM32F103RC"] = sym_box(
    "STM32F103RC",
    left=[("VBAT", "1", PW), ("VDD@1", "32", PW), ("VDD@2", "48", PW), ("VDD@3", "64", PW),
          ("VDD@4", "19", PW), ("VDDA", "13", PW), None,
          ("NRST", "7", IO), ("BOOT0", "60", I), ("PD0-OSC_IN", "5", I), ("PD1-OSC_OUT", "6", O),
          None,
          ("PC0", "8", IO), ("PC1", "9", IO), ("PC2", "10", IO), ("PC3", "11", IO),
          ("PC4", "24", IO), ("PC5", "25", IO), ("PC6", "37", IO), ("PC7", "38", IO),
          ("PC8", "39", IO), ("PC9", "40", IO), ("PC10", "51", IO), ("PC11", "52", IO),
          ("PC12", "53", IO), ("PC13", "2", IO), ("PC14-OSC32_IN", "3", IO),
          ("PC15-OSC32_OUT", "4", IO), ("PD2", "54", IO), None,
          ("VSSA", "12", PW), ("VSS@1", "31", PW), ("VSS@2", "47", PW), ("VSS@3", "63", PW),
          ("VSS@4", "18", PW)],
    right=[("PA0-WKUP", "14", IO), ("PA1", "15", IO), ("PA2", "16", IO), ("PA3", "17", IO),
           ("PA4", "20", IO), ("PA5", "21", IO), ("PA6", "22", IO), ("PA7", "23", IO),
           ("PA8", "41", IO), ("PA9", "42", IO), ("PA10", "43", IO), ("PA11-USBDM", "44", IO),
           ("PA12-USBDP", "45", IO), ("PA13-SWDIO", "46", IO), ("PA14-SWCLK", "49", IO),
           ("PA15", "50", IO), None,
           ("PB0", "26", IO), ("PB1", "27", IO), ("PB2-BOOT1", "28", IO), ("PB3-SWO", "55", IO),
           ("PB4", "56", IO), ("PB5", "57", IO), ("PB6", "58", IO), ("PB7", "59", IO),
           ("PB8", "61", IO), ("PB9", "62", IO), ("PB10", "29", IO), ("PB11", "30", IO),
           ("PB12-I2S2_WS", "33", IO), ("PB13-I2S2_CK", "34", IO), ("PB14", "35", IO),
           ("PB15-I2S2_SD", "36", IO)],
    width=g(14))

S["PCM5102A"] = sym_box(
    "PCM5102A",
    left=[("DVDD", "20", PW), ("AVDD", "8", PW), ("CPVDD", "1", PW), None,
          ("SCK", "12", I), ("BCK", "13", I), ("LRCK", "15", I), ("DIN", "14", I), None,
          ("XSMT", "17", I), ("FMT", "16", I), ("FLT", "11", I), ("DEMP", "10", I), None,
          ("DGND", "19", PW), ("AGND", "9", PW), ("CPGND", "3", PW)],
    right=[("OUTL", "6", O), ("OUTR", "7", O), None, ("CAPP", "2", P_), ("CAPM", "4", P_),
           ("VNEG", "5", P_), None, ("LDOO", "18", P_)],
    width=g(10))

S["TLV755"] = sym_box("TLV755", left=[("IN", "1", PW), ("EN", "3", I), ("GND", "2", PW)],
                      right=[("OUT", "5", PW), ("NC", "4", NC_)], width=g(6))

S["TEN8WI"] = sym_box("TEN8WI",
                      left=[("+VIN@22", "22", PW), ("+VIN@23", "23", PW), None,
                            ("ON/OFF", "1", I), None, ("-VIN@2", "2", PW), ("-VIN@3", "3", PW)],
                      right=[("+VOUT", "14", PW), None, None, None, None, None, ("-VOUT", "16", PW)],
                      width=g(10))

S["USBLC6"] = sym_box("USBLC6", left=[("I/O1@1", "1", IO), ("I/O2@3", "3", IO), ("GND", "2", PW)],
                      right=[("I/O1@6", "6", IO), ("I/O2@4", "4", IO), ("VBUS", "5", PW)],
                      width=g(6))

S["CONN_PWR"] = sym_box("CONN_PWR", right=[("+VIN", "1", P_), ("-VIN", "2", P_)],
                        width=g(4), pin_len="short")
S["CONN_AUDIO"] = sym_box("CONN_AUDIO", left=[("L", "1", P_), ("GND", "2", P_), ("R", "3", P_)],
                          width=g(4), pin_len="short")
S["CONN_USBB"] = sym_box("CONN_USBB", right=[("VBUS", "1", P_), ("D-", "2", P_), ("D+", "3", P_),
                                              ("GND", "4", P_), None, ("SHIELD@5", "5", P_),
                                              ("SHIELD@6", "6", P_)],
                         width=g(6), pin_len="short")
S["CONN_SWD"] = sym_box("CONN_SWD",
                        left=[("VTREF", "1", P_), ("GND@3", "3", P_), ("GND@5", "5", P_),
                              ("KEY", "7", NC_), ("GNDDET", "9", P_)],
                        right=[("SWDIO", "2", P_), ("SWCLK", "4", P_), ("SWO", "6", P_),
                               ("NC", "8", NC_), ("NRST", "10", P_)],
                        width=g(6), pin_len="short")

PACKAGES = build_packages()

SHEETS = [Sheet(1, "Ingresso 24 VDC EN 50155 e alimentazioni"),
          Sheet(2, "Microcontrollore STM32F103RC, clock, SWD, LED diagnostica"),
          Sheet(3, "DAC audio I2S PCM5102A-Q1 e uscita di linea"),
          Sheet(4, "Interfaccia USB 2.0 Full-Speed (porta di manutenzione)")]


def add(sheet, ref, sym, pkg, value, gx, gy, rot=0, nets=None, **attrs):
    p = Part(ref, S[sym], pkg, value, g(gx), g(gy), rot, attrs, nets or {}, sheet)
    SHEETS[sheet - 1].parts.append(p)
    return p


def R(sheet, ref, val, gx, gy, n1, n2, rot=270, pkg="R0603", **a):
    a.setdefault("Descrizione", f"Resistore {val} 1% {pkg[1:]} 0.1W")
    return add(sheet, ref, "R", pkg, val, gx, gy, rot, {"1": n1, "2": n2}, **a)


def C(sheet, ref, val, gx, gy, n1, n2, rot=270, pkg="C0603", desc=None, **a):
    a.setdefault("Descrizione", desc or f"Condensatore ceramico {val} 50V X7R {pkg[1:]}")
    return add(sheet, ref, "C", pkg, val, gx, gy, rot, {"1": n1, "2": n2}, **a)


def LED(sheet, ref, color, mpn, gx, gy, anode, cathode="GND", rot=270):
    return add(sheet, ref, "LED", "LED0805", color, gx, gy, rot, {"A": anode, "K": cathode},
               MPN=mpn, Costruttore="Kingbright",
               Descrizione=f"LED {color} 0805, -40...+85 C")


# =================================================================== FOGLIO 1
s = 1
add(s, "J1", "CONN_PWR", "TB2_5.08", "IN 24VDC", 12, 86, 0,
    {"+VIN": "VIN_P_RAW", "-VIN": "VIN_N"},
    MPN="MSTB 2,5/2-G-5,08 + spina MSTB 2,5/2-ST-5,08", Costruttore="Phoenix Contact",
    Descrizione="Morsettiera innestabile 2 poli passo 5.08, ingresso batteria veicolo")
add(s, "MH1", "MH", "MH_3.2_PE", "M3 PE", 24, 79, 0, {"PE": "PE"}, MPN="-", Costruttore="-",
    Descrizione="Foro di fissaggio M3 metallizzato: collegamento PE alla cassa tramite vite")
add(s, "F1", "FUSE", "FUSE2410", "1A T", 28, 90, 0, {"1": "VIN_P_RAW", "2": "VIN_F"},
    MPN="0154001.DRT", Costruttore="Littelfuse", Descrizione="Fusibile SMD NANO2 1 A ritardato 125V")
add(s, "D2", "TVSB", "SMC", "SMCJ33CA", 40, 86, 90, {"1": "VIN_N", "2": "VIN_F"},
    MPN="SMCJ33CA", Costruttore="Littelfuse",
    Descrizione="TVS bidirezionale 1500 W, Vwm 33 V (sovratensioni / surge)")
add(s, "D1", "SCHOTTKY", "SMA", "STPS2H100A", 52, 90, 0, {"A": "VIN_F", "K": "VIN_RP"},
    MPN="STPS2H100A", Costruttore="STMicroelectronics",
    Descrizione="Schottky 100 V 2 A: protezione inversione polarita' e blocco hold-up")
C(s, "C3", "1u", 64, 86, "VIN_RP", "VIN_N", pkg="C1210", desc="Ceramico 1 uF 100V X7R 1210 (filtro X)")
add(s, "L1", "CMC", "CMC_SMD_4", "2x1mH 1A", 78, 87, 0,
    {"1": "VIN_RP", "2": "VIN_N", "4": "VIN_FILT", "3": "VIN_RTN"},
    MPN="da definire (es. Wurth WE-SL5 / Bourns SRF)", Costruttore="-",
    Descrizione="Induttanza modo comune 2x1 mH, >=1 A, 100 V, -40...+125 C")
C(s, "C4", "2u2", 92, 86, "VIN_FILT", "VIN_RTN", pkg="C1210", desc="Ceramico 2.2 uF 100V X7R 1210")
add(s, "C5", "CP", "CAP_SMD_10X10", "220u 50V", 100, 86, 270, {"1": "VIN_FILT", "2": "VIN_RTN"},
    MPN="EEE-FK1H221P", Costruttore="Panasonic",
    Descrizione="Elettrolitico 220 uF 50 V, -40...+105 C, lunga vita (hold-up classe S2)")
add(s, "C6", "CP", "CAP_SMD_10X10", "220u 50V", 108, 86, 270, {"1": "VIN_FILT", "2": "VIN_RTN"},
    MPN="EEE-FK1H221P", Costruttore="Panasonic",
    Descrizione="Elettrolitico 220 uF 50 V, -40...+105 C, lunga vita (hold-up classe S2)")
R(s, "R2", "10k", 116, 92, "VIN_FILT", "LED_VIN_A", pkg="R0805",
  Descrizione="Resistore 10k 1% 0805 0.125W (LED ingresso)")
LED(s, "D4", "verde", "APT2012LZGCK", 116, 82, "LED_VIN_A", "VIN_RTN")
add(s, "U1", "TEN8WI", "DIP24_MOD", "TEN 8-2411WI", 132, 86, 0,
    {"+VIN@22": "VIN_FILT", "+VIN@23": "VIN_FILT", "-VIN@2": "VIN_RTN", "-VIN@3": "VIN_RTN",
     "+VOUT": "+5V", "-VOUT": "GND"},
    MPN="TEN 8-2411WI", Costruttore="TRACO Power",
    Descrizione="DC/DC isolato 8 W, 9-36 VDC -> 5 V 1.6 A, certificato EN 50155, DIP-24")
C(s, "C7", "10u", 146, 86, "+5V", "GND", pkg="C1206", desc="Ceramico 10 uF 16V X7R 1206")
add(s, "D3", "TVSU", "SMA", "SMAJ6.0A", 152, 86, 90, {"A": "GND", "K": "+5V"},
    MPN="SMAJ6.0A", Costruttore="Littelfuse", Descrizione="TVS 400 W 6 V, protezione rail 5 V")
YDESC = "Ceramico a disco 4.7 nF classe Y2 300 VAC, passo 7.5 mm"
C(s, "C1", "4n7 Y2", 22, 60, "VIN_F", "PE", pkg="CAP_DISC_7.5", desc=YDESC + " (primario -> PE)",
  MPN="da definire (Y2, es. Murata serie DE2)")
C(s, "C2", "4n7 Y2", 30, 60, "VIN_N", "PE", pkg="CAP_DISC_7.5", desc=YDESC + " (primario -> PE)",
  MPN="da definire (Y2, es. Murata serie DE2)")
R(s, "R1", "1M", 42, 60, "GND", "PE", pkg="R2512",
  Descrizione="Resistore 1 M 2512 1 W alta tensione: scarica statica massa logica -> PE")
C(s, "C9", "4n7 Y2", 50, 60, "GND", "PE", pkg="CAP_DISC_7.5", desc=YDESC + " (massa logica -> PE)",
  MPN="da definire (Y2, es. Murata serie DE2)")
# rail 3V3 digitale
C(s, "C10", "1u", 64, 60, "+5V", "GND", pkg="C0805", desc="Ceramico 1 uF 25V X7R 0805")
add(s, "U2", "TLV755", "SOT23-5", "TLV75533PDBVR", 80, 61, 0,
    {"IN": "+5V", "EN": "+5V", "GND": "GND", "OUT": "+3V3"},
    MPN="TLV75533PDBVR", Costruttore="Texas Instruments",
    Descrizione="LDO 3.3 V 500 mA, -40...+125 C")
C(s, "C11", "2u2", 96, 60, "+3V3", "GND", pkg="C0805", desc="Ceramico 2.2 uF 16V X7R 0805")
R(s, "R3", "680", 104, 64, "+3V3", "LED_3V3_A", pkg="R0603")
LED(s, "D5", "verde", "APT2012LZGCK", 104, 54, "LED_3V3_A")
# rail 3V3 analogico
add(s, "FB1", "FB", "FB0603", "220R@100M", 70, 36, 0, {"1": "+5V", "2": "+5V_A"},
    MPN="BLM18PG221SN1D", Costruttore="Murata", Descrizione="Ferrite 220 ohm @100 MHz 1.4 A 0603")
C(s, "C12", "1u", 64, 26, "+5V_A", "GND", pkg="C0805", desc="Ceramico 1 uF 25V X7R 0805")
add(s, "U3", "TLV755", "SOT23-5", "TLV75533PDBVR", 80, 27, 0,
    {"IN": "+5V_A", "EN": "+5V_A", "GND": "GND", "OUT": "+3V3A"},
    MPN="TLV75533PDBVR", Costruttore="Texas Instruments",
    Descrizione="LDO 3.3 V 500 mA, -40...+125 C")
C(s, "C13", "2u2", 96, 26, "+3V3A", "GND", pkg="C0805", desc="Ceramico 2.2 uF 16V X7R 0805")
# monitor e test point
R(s, "R4", "10k", 116, 66, "+5V", "VMON_5V")
R(s, "R5", "10k", 116, 50, "VMON_5V", "GND")
C(s, "C14", "100n", 124, 50, "VMON_5V", "GND")
add(s, "TP1", "TP", "TP_1.5", "TP", 136, 62, 0, {"TP": "+5V"}, Descrizione="Test point")
add(s, "TP2", "TP", "TP_1.5", "TP", 142, 62, 0, {"TP": "+3V3"}, Descrizione="Test point")
add(s, "TP3", "TP", "TP_1.5", "TP", 148, 62, 0, {"TP": "+3V3A"}, Descrizione="Test point")
add(s, "TP4", "TP", "TP_1.5", "TP", 154, 62, 0, {"TP": "GND"}, Descrizione="Test point")
add(s, "TP5", "TP", "TP_1.5", "TP", 136, 48, 0, {"TP": "VIN_FILT"}, Descrizione="Test point (lato primario)")
add(s, "TP6", "TP", "TP_1.5", "TP", 142, 48, 0, {"TP": "VIN_RTN"}, Descrizione="Test point (lato primario)")

SHEETS[0].frames += [
    (g(5), g(72), g(160), g(108), "INGRESSO BATTERIA 24 VDC (lato primario, non isolato) -> DC/DC isolato"),
    (g(5), g(44), g(128), g(70), "PROTEZIONE MASSA / PE  -  LDO 3V3 DIGITALE  -  DIAGNOSTICA"),
    (g(5), g(18), g(105), g(42), "LDO 3V3 ANALOGICO (DAC)"),
    (g(130), g(44), g(160), g(70), "TEST POINT")]
SHEETS[0].notes += [
    (g(7), g(68), "Y-cap e RC verso PE: montare solo se compatibili", 1.6),
    (g(7), g(66.2), "con la prova di isolamento (EN 50155 / EN 50124-1).", 1.6),
    (g(110), g(42), "Un = 24 VDC  (EN 50155: 0.7-1.25 Un continuo = 16.8-30 V;", 1.8),
    (g(110), g(40.6), "0.6 Un 100 ms = 14.4 V; 1.4 Un 1 s = 33.6 V)", 1.8),
    (g(110), g(38.2), "Interruzione classe S2 (10 ms): hold-up C5+C6 = 440 uF", 1.8),
    (g(110), g(36.8), "t = C(V1^2-V2^2)/2P = 440u(15.9^2-9^2)/(2*2.5W) = 15 ms", 1.8),
    (g(110), g(34.4), "VMON_5V -> PA0 (ADC): diagnostica rail 5 V", 1.8),
    (g(110), g(32.0), "U1 pin 1 (ON/OFF) aperto = acceso: verificare datasheet", 1.8),
    (g(110), g(30.6), "TRACO prima del layout (pin-out DIP-24 standard).", 1.8),
]

# =================================================================== FOGLIO 2
s = 2
mcu_nets = {
    "VBAT": "+3V3", "VDD@1": "+3V3", "VDD@2": "+3V3", "VDD@3": "+3V3", "VDD@4": "+3V3",
    "VDDA": "VDDA", "VSSA": "GND", "VSS@1": "GND", "VSS@2": "GND", "VSS@3": "GND", "VSS@4": "GND",
    "NRST": "NRST", "BOOT0": "BOOT0", "PD0-OSC_IN": "HSE_IN", "PD1-OSC_OUT": "HSE_OUT",
    "PA0-WKUP": "VMON_5V", "PA11-USBDM": "USB_DM", "PA12-USBDP": "USB_DP",
    "PA13-SWDIO": "SWDIO", "PA14-SWCLK": "SWCLK", "PB3-SWO": "SWO", "PB2-BOOT1": "BOOT1",
    "PB0": "LED_RUN", "PB1": "LED_ERR", "PC4": "LED_AUDIO", "PC5": "LED_USB",
    "PB12-I2S2_WS": "I2S_LRCK", "PB13-I2S2_CK": "I2S_BCK", "PB15-I2S2_SD": "I2S_DATA",
    "PC6": "I2S_MCK", "PC8": "USB_DP_PU", "PC9": "USB_VBUS_DET", "PC10": "DAC_XSMT",
}
add(s, "U4", "STM32F103RC", "LQFP64", "STM32F103RCT6", 82, 62, 0, mcu_nets,
    MPN="STM32F103RCT6 (variante -40...+105 C: STM32F103RCT7)", Costruttore="STMicroelectronics",
    Descrizione="MCU Cortex-M3 72 MHz, 256 KB Flash, I2S2/3, USB FS, LQFP64")
for i, ref in enumerate(("C20", "C21", "C22", "C23")):
    C(s, ref, "100n", 12 + 6 * i, 100, "+3V3", "GND")
C(s, "C24", "4u7", 36, 100, "+3V3", "GND", pkg="C0805", desc="Ceramico 4.7 uF 16V X7R 0805")
C(s, "C25", "100n", 42, 100, "+3V3", "GND")
add(s, "FB2", "FB", "FB0603", "220R@100M", 18, 84, 0, {"1": "+3V3", "2": "VDDA"},
    MPN="BLM18PG221SN1D", Costruttore="Murata", Descrizione="Ferrite 220 ohm @100 MHz 0603 (VDDA)")
C(s, "C26", "1u", 28, 80, "VDDA", "GND", pkg="C0805", desc="Ceramico 1 uF 16V X7R 0805")
C(s, "C27", "10n", 34, 80, "VDDA", "GND")
add(s, "Y1", "XTAL4", "XTAL3225", "8MHz", 20, 58, 0,
    {"1": "HSE_IN", "3": "HSE_OUT", "GND@2": "GND", "GND@4": "GND"},
    MPN="da definire (8 MHz, CL 10 pF, +/-20 ppm, -40...+85 C, 3225)", Costruttore="-",
    Descrizione="Quarzo 8 MHz SMD 3.2x2.5 (HSE -> PLL 72 MHz / USB 48 MHz)")
C(s, "C29", "12p", 12, 48, "HSE_IN", "GND", desc="Ceramico 12 pF 50V C0G 0603")
C(s, "C30", "12p", 28, 48, "HSE_OUT", "GND", desc="Ceramico 12 pF 50V C0G 0603")
C(s, "C28", "100n", 12, 30, "NRST", "GND")
R(s, "R10", "10k", 22, 30, "BOOT0", "GND")
R(s, "R11", "10k", 32, 30, "BOOT1", "GND")
add(s, "J2", "CONN_SWD", "SWD_2X5_1.27", "SWD", 134, 96, 0,
    {"VTREF": "+3V3", "GND@3": "GND", "GND@5": "GND", "GNDDET": "GND", "SWDIO": "SWDIO",
     "SWCLK": "SWCLK", "SWO": "SWO", "NRST": "NRST"},
    MPN="FTSH-105-01-L-DV-K", Costruttore="Samtec",
    Descrizione="Header 2x5 1.27 mm Cortex Debug (SWD), solo produzione/manutenzione")
leds = [("R12", "1k", "D10", "verde", "APT2012LZGCK", "LED_RUN", "RUN"),
        ("R13", "1k", "D11", "rosso", "APT2012SURCK", "LED_ERR", "ERR"),
        ("R14", "1k", "D12", "giallo", "APT2012SYCK", "LED_AUDIO", "AUDIO"),
        ("R15", "150", "D13", "blu", "APT2012QBC/D", "LED_USB", "USB")]
for i, (rr, rv, dd, col, mpn, net, fn) in enumerate(leds):
    x = 124 + 10 * i
    R(s, rr, rv, x, 64, net, f"{net}_A")
    LED(s, dd, col, mpn, x, 52, f"{net}_A")
SHEETS[1].frames += [
    (g(5), g(92), g(50), g(108), "DISACCOPPIAMENTO VDD / VBAT"),
    (g(5), g(72), g(50), g(90), "VDDA (filtro LC)"),
    (g(5), g(40), g(50), g(70), "CLOCK HSE 8 MHz"),
    (g(5), g(20), g(50), g(38), "RESET / BOOT"),
    (g(118), g(84), g(160), g(108), "DEBUG SWD"),
    (g(118), g(40), g(160), g(76), "LED DIAGNOSTICA (pannello frontale)")]
SHEETS[1].notes += [
    (g(120), g(37), "LED: RUN verde (heartbeat 1 Hz), ERR rosso (guasto / watchdog),", 1.8),
    (g(120), g(35.6), "AUDIO giallo (stream I2S attivo), USB blu (enumerato).", 1.8),
    (g(120), g(33.2), "I2S2 master TX: WS=PB12 CK=PB13 SD=PB15 MCK=PC6 (256 fs).", 1.8),
    (g(120), g(31.8), "STM32F101: stesso pin-out LQFP64 ma SENZA I2S e USB.", 1.8),
    (g(120), g(30.4), "Abilitare IWDG e PVD/BOR nel firmware.", 1.8),
]

# =================================================================== FOGLIO 3
s = 3
add(s, "U5", "PCM5102A", "TSSOP20", "PCM5102AQPWRQ1", 82, 62, 0,
    {"DVDD": "+3V3", "AVDD": "+3V3A", "CPVDD": "+3V3A", "SCK": "DAC_SCK", "BCK": "DAC_BCK",
     "LRCK": "DAC_LRCK", "DIN": "DAC_DIN", "XSMT": "DAC_XSMT", "FMT": "GND", "FLT": "GND",
     "DEMP": "GND", "DGND": "GND", "AGND": "GND", "CPGND": "GND", "OUTL": "DAC_OUTL",
     "OUTR": "DAC_OUTR", "CAPP": "DAC_CAPP", "CAPM": "DAC_CAPM", "VNEG": "DAC_VNEG",
     "LDOO": "DAC_LDOO"},
    MPN="PCM5102AQPWRQ1", Costruttore="Texas Instruments",
    Descrizione="DAC audio stereo 32 bit 384 kHz I2S, 2.1 Vrms, AEC-Q100 -40...+125 C, TSSOP-20")
for i, (ref, a, b) in enumerate((("R30", "I2S_MCK", "DAC_SCK"), ("R31", "I2S_BCK", "DAC_BCK"),
                                 ("R32", "I2S_LRCK", "DAC_LRCK"), ("R33", "I2S_DATA", "DAC_DIN"))):
    R(s, ref, "33", 32, 66 - 6 * i, a, b, rot=0,
      Descrizione="Resistore 33 ohm 0603: terminazione serie linea I2S")
R(s, "R34", "0 DNP", 44, 30, "DAC_SCK", "GND",
  Descrizione="0 ohm NON MONTATO: con R34 montata e R30 tolta il DAC usa il PLL interno su BCK")
R(s, "R35", "10k", 54, 30, "DAC_XSMT", "GND", Descrizione="Pull-down 10k: DAC in mute durante il reset")
C(s, "C31", "100n", 12, 100, "+3V3", "GND")
C(s, "C32", "10u", 18, 100, "+3V3", "GND", pkg="C0805", desc="Ceramico 10 uF 10V X7R 0805")
C(s, "C33", "100n", 28, 100, "+3V3A", "GND")
C(s, "C34", "10u", 34, 100, "+3V3A", "GND", pkg="C0805", desc="Ceramico 10 uF 10V X7R 0805")
C(s, "C35", "100n", 44, 100, "+3V3A", "GND")
C(s, "C36", "10u", 50, 100, "+3V3A", "GND", pkg="C0805", desc="Ceramico 10 uF 10V X7R 0805")
C(s, "C37", "2u2", 116, 60, "DAC_CAPP", "DAC_CAPM", pkg="C0805",
  desc="Ceramico 2.2 uF 16V X7R 0805 (charge pump)")
C(s, "C38", "2u2", 124, 60, "DAC_VNEG", "GND", pkg="C0805", desc="Ceramico 2.2 uF 16V X7R 0805")
C(s, "C39", "1u", 132, 60, "DAC_LDOO", "GND", pkg="C0805", desc="Ceramico 1 uF 16V X7R 0805")
R(s, "R36", "470", 112, 90, "DAC_OUTL", "AOUT_L", rot=0)
R(s, "R37", "470", 112, 80, "DAC_OUTR", "AOUT_R", rot=0)
C(s, "C40", "2n2", 120, 92, "AOUT_L", "GND", desc="Ceramico 2.2 nF 50V C0G 0603 (filtro RC uscita)")
C(s, "C41", "2n2", 128, 92, "AOUT_R", "GND", desc="Ceramico 2.2 nF 50V C0G 0603 (filtro RC uscita)")
add(s, "D30", "TVSB", "SOD323", "PESD5V0S1BA", 136, 92, 90, {"1": "GND", "2": "AOUT_L"},
    MPN="PESD5V0S1BA", Costruttore="Nexperia", Descrizione="Protezione ESD bidirezionale 5 V SOD-323")
add(s, "D31", "TVSB", "SOD323", "PESD5V0S1BA", 146, 92, 90, {"1": "GND", "2": "AOUT_R"},
    MPN="PESD5V0S1BA", Costruttore="Nexperia", Descrizione="Protezione ESD bidirezionale 5 V SOD-323")
add(s, "J3", "CONN_AUDIO", "TB3_3.81", "LINE OUT", 152, 60, 0,
    {"L": "AOUT_L", "GND": "GND", "R": "AOUT_R"},
    MPN="MC 1,5/3-G-3,81 (1803280) + spina", Costruttore="Phoenix Contact",
    Descrizione="Morsettiera innestabile 3 poli passo 3.81: uscita linea verso amplificatore PA")
SHEETS[2].frames += [
    (g(5), g(92), g(58), g(108), "DISACCOPPIAMENTO DVDD / AVDD / CPVDD"),
    (g(5), g(42), g(46), g(76), "BUS I2S DA MCU (terminazione serie)"),
    (g(5), g(20), g(62), g(40), "OPZIONI CLOCK / MUTE"),
    (g(104), g(48), g(138), g(70), "CHARGE PUMP / LDO INTERNO"),
    (g(140), g(48), g(160), g(70), "CONNETTORE USCITA"),
    (g(104), g(74), g(160), g(104), "FILTRO USCITA + ESD")]
SHEETS[2].notes += [
    (g(66), g(40), "Configurazione hardware PCM5102A:", 1.8),
    (g(66), g(38.6), "FMT=0 -> formato I2S, FLT=0 -> filtro FIR normale,", 1.8),
    (g(66), g(37.2), "DEMP=0 -> de-enfasi off, XSMT da MCU (PC10): 0=mute.", 1.8),
    (g(66), g(35.8), "SCK = MCLK 256 fs da PC6 (I2S2_MCK).", 1.8),
    (g(66), g(33.4), "Uscita DirectPath riferita a massa: nessun condensatore", 1.8),
    (g(66), g(32.0), "di disaccoppiamento DC; 2.1 Vrms full scale su >= 1 kohm.", 1.8),
]

# =================================================================== FOGLIO 4
s = 4
add(s, "J4", "CONN_USBB", "USB_B_THT", "USB-B", 14, 72, 0,
    {"VBUS": "USB_VBUS", "D-": "USB_DM_C", "D+": "USB_DP_C", "GND": "GND",
     "SHIELD@5": "USB_SHIELD", "SHIELD@6": "USB_SHIELD"},
    MPN="61400416121", Costruttore="Wurth Elektronik",
    Descrizione="Connettore USB 2.0 tipo B femmina THT (robusto, porta di manutenzione)")
add(s, "U6", "USBLC6", "SOT23-6", "USBLC6-2SC6", 48, 72, 0,
    {"I/O1@1": "USB_DM_C", "I/O1@6": "USB_DM_C", "I/O2@3": "USB_DP_C", "I/O2@4": "USB_DP_C",
     "GND": "GND", "VBUS": "USB_VBUS"},
    MPN="USBLC6-2SC6", Costruttore="STMicroelectronics",
    Descrizione="Protezione ESD USB IEC 61000-4-2 livello 4")
add(s, "L2", "CMC", "CMC_0805_4", "90R@100M", 78, 73, 0,
    {"1": "USB_DM_C", "4": "USB_DM_F", "2": "USB_DP_C", "3": "USB_DP_F"},
    MPN="744231091", Costruttore="Wurth Elektronik",
    Descrizione="Induttanza modo comune USB 90 ohm @100 MHz 0805")
R(s, "R40", "22", 100, 76, "USB_DM_F", "USB_DM", rot=0,
  Descrizione="Resistore 22 ohm 0603: adattamento impedenza USB FS")
R(s, "R41", "22", 100, 70, "USB_DP_F", "USB_DP", rot=0,
  Descrizione="Resistore 22 ohm 0603: adattamento impedenza USB FS")
R(s, "R42", "1k5", 124, 72, "USB_DP", "USB_DP_PU",
  Descrizione="Pull-up 1.5k su D+ comandato da PC8 (soft-connect)")
R(s, "R43", "22k", 60, 42, "USB_VBUS", "USB_VBUS_DET")
R(s, "R44", "33k", 60, 20, "USB_VBUS_DET", "GND")
C(s, "C42", "100n", 70, 20, "USB_VBUS_DET", "GND")
C(s, "C43", "1u", 48, 36, "USB_VBUS", "GND", pkg="C0805", desc="Ceramico 1 uF 16V X7R 0805")
R(s, "R45", "1M", 14, 36, "USB_SHIELD", "GND", pkg="R1206",
  Descrizione="Resistore 1 M 1206 200 V: schermo USB -> massa")
C(s, "C44", "4n7 2kV", 24, 36, "USB_SHIELD", "GND", pkg="C1812",
  desc="Ceramico 4.7 nF 2 kV X7R 1812: schermo USB -> massa")
SHEETS[3].frames += [
    (g(5), g(56), g(140), g(92), "USB 2.0 FS: connettore -> ESD -> CMC -> 22 ohm -> MCU (PA11/PA12)"),
    (g(5), g(12), g(36), g(52), "SCHERMO"),
    (g(40), g(12), g(84), g(52), "RILEVAMENTO VBUS (PC9, 5V tolerant)")]
SHEETS[3].notes += [
    (g(90), g(50), "Dispositivo self-powered: VBUS usato solo per il rilevamento", 1.8),
    (g(90), g(48.6), "del PC (divisore 22k/33k -> 3.0 V su PC9).", 1.8),
    (g(90), g(46.2), "Massa USB = massa logica, gia' isolata dalla batteria del", 1.8),
    (g(90), g(44.8), "veicolo dal DC/DC U1. Se serve isolare anche il PC:", 1.8),
    (g(90), g(43.4), "inserire isolatore USB (es. ADuM3160) tra L2 e R40/R41.", 1.8),
    (g(90), g(41.0), "Layout: coppia differenziale 90 ohm, stub minimi.", 1.8),
]


import eagle as _eagle
_eagle.WIRED |= {"LED_VIN_A", "LED_3V3_A", "LED_RUN_A", "LED_ERR_A", "LED_AUDIO_A", "LED_USB_A"}


def all_parts():
    return [p for sh in SHEETS for p in sh.parts]
