"""Software di collaudo HW-AUD (procedura HW-AUD-004).

Esempi:
  python3 collaudo.py --sn HWA-000123 --operatore "M. Rossi" --stadio scheda
  python3 collaudo.py --sn HWA-000123 --operatore "M. Rossi" --stadio finale
  python3 collaudo.py --sn SIM-0001 --operatore prova --stadio completo --sim --auto   (simulazione)

Stadi:
  scheda  : A ispezione, B alimentazione scheda, P programmazione SWD, F prova funzionale (cavo USB diretto)
  finale  : I continuità PE e isolamento, F prova funzionale tramite i connettori a pannello, T tenuta, Z chiusura
  completo: tutte le fasi in sequenza (per la simulazione)"""
import argparse
import datetime as dt
import json
import os
import sys
import time

import audio
import instruments as ins
import programmer
import report
import ui
from dut import DutError, SerialDut, SimDut

SW_VERSION = "1.0"
PROCEDURA = "HW-AUD-004 rev. A"
STADI = {"scheda": ["A", "B", "P", "F"], "finale": ["I", "F", "T", "Z"],
         "completo": ["A", "B", "P", "F", "I", "F", "T", "Z"]}
HERE = os.path.dirname(os.path.abspath(__file__))


class Abort(Exception):
    pass


class Collaudo:
    def __init__(self, args, station, limits):
        self.a, self.st, self.lim = args, station, limits
        self.sim = args.sim
        self.res = []
        self.dut = None
        self.psu = ins.make_psu(station.get("alimentatore", {}), self.sim)
        self.info = {"uid": "-", "fw": "-", "fw_sha256": None}

    # ------------------------------------------------------------------ registrazione
    def record(self, pid, value, descr=None, ok=None, note="", unit=None):
        lim = self.lim.get(pid, {})
        lo, hi = lim.get("min"), lim.get("max")
        if ok is None:
            ok = value is not None and (lo is None or value >= lo) and (hi is None or value <= hi)
        r = {"id": pid, "descr": descr or lim.get("descr", pid), "valore": value, "min": lo, "max": hi,
             "unita": unit or lim.get("unita"), "esito": bool(ok), "nota": note,
             "ora": dt.datetime.now().strftime("%H:%M:%S")}
        self.res.append(r)
        v = report.fmt(value) if value is not None else ""
        ui.log(f"  {pid:5s} {'OK' if ok else 'NO':2s}  {r['descr']}: {v} {r['unita'] or ''}"
               + (f"  [{report.fmt(lo)} .. {report.fmt(hi)}]" if lo is not None or hi is not None else "")
               + (f"  ({note})" if note else ""))
        if not ok and self.a.stop:
            raise Abort(pid)
        return ok

    # ------------------------------------------------------------------ DUT
    def connect(self):
        if self.dut:
            self.dut.close()
        self.dut = SimDut() if self.sim else SerialDut(self.st.get("dut", {}).get("porta"))
        return self.dut

    def power(self, volt, ilim=0.3, settle=2.0):
        self.psu.set(volt, ilim)
        self.psu.output(True)
        ins.wait(settle, self.sim)

    # ================================================================== FASI
    def fase_A(self):
        ui.log("\n== A. Ispezione visiva (IPC-A-610 classe 3) ==")
        voci = [
            ("A01", "Assenza di danni, saldature conformi, nessun corto visibile"),
            ("A02", "Polarità C5, C6, D1, D2, D3, LED e orientamento U1, U2, U3, U4, U5, U6 corretti"),
            ("A03", "Condensatori Y2 C1, C2, C9 e R1 (2512) montati; nessun residuo sulle barriere di isolamento"),
            ("A04", "Etichetta numero di serie applicata e leggibile"),
        ]
        for pid, d in voci:
            self.record(pid, None, d, ok=ins.confirm(d + "?", self.sim))

    def fase_B(self):
        ui.log("\n== B. Scheda non programmata: resistenze e alimentazione ==")
        ui.instruct("Scheda sul piano ESD, alimentatore SPENTO. Misurare con il multimetro le resistenze verso TP4 (GND).")
        self.record("B01", ins.measure("ohm_short", "Resistenza TP1 (+5V) - TP4 [ohm]", self.sim))
        self.record("B02", ins.measure("ohm_short", "Resistenza TP2 (+3V3) - TP4 [ohm]", self.sim))
        ui.instruct("Collegare il cavo TC-07 (alimentazione da banco) al morsetto J1: rosso = J1.1, nero = J1.2.")
        self.power(24.0, 0.15)
        self.record("B03", self.psu.meas_i() * 1000)
        self.record("B04", ins.measure("v_tp5", "Tensione TP5 - TP6 [V]", self.sim))
        self.record("B05", ins.measure("v_tp1", "Tensione TP1 - TP4 [V]", self.sim))
        self.record("B06", ins.measure("v_tp2", "Tensione TP2 - TP4 [V]", self.sim))
        self.record("B07", ins.measure("v_tp3", "Tensione TP3 - TP4 [V]", self.sim))
        self.record("B08", None, "LED D4 (24V IN) e D5 (3V3) accesi",
                    ok=ins.confirm("I LED D4 (24V IN) e D5 (3V3) sono accesi", self.sim))

    def fase_P(self):
        ui.log("\n== P. Programmazione firmware di collaudo (SWD, J2) ==")
        img = os.path.join(HERE, self.st.get("firmware_collaudo", "../firmware/build/hwaud_testfw.elf"))
        ui.instruct("Collegare l'ST-LINK al connettore J2 con il cavo TC-04 (piattina 10 poli 1,27 mm, pin 1 = segno rosso).")
        ok, log = programmer.program(self.st.get("programmatore", {}), img, self.sim)
        self.info["fw_sha256"] = programmer.sha256(img) if os.path.exists(img) else None
        self.record("P01", None, f"Programmazione e verifica {os.path.basename(img)}", ok=ok,
                    note=(log.strip().splitlines() or [""])[-1][:80])
        ui.instruct("Scollegare l'ST-LINK.")

    def fase_F(self):
        finale = self.res and any(r["id"].startswith("I") for r in self.res) or self.a.stadio == "finale"
        ui.log("\n== F. Prova funzionale " + ("tramite i connettori a pannello ==" if finale else "della scheda =="))
        if finale:
            ui.instruct("Collegare: TC-01 (alimentazione) a X1, TC-02 (audio) a X2, TC-03 (USB con isolatore) a X3.")
        else:
            ui.instruct("Collegare TC-03 (USB con isolatore) a J4 e il cavo TC-08 (uscita audio) ai morsetti J3.")
        self.power(24.0, 0.3)
        self.record("F01", self.psu.meas_i() * 1000)
        t0 = time.time()
        try:
            d = self.connect()
        except DutError as e:
            self.record("F02", None, ok=False, note=str(e))
            raise Abort("F02")
        self.record("F02", round(d.enum_time if not self.sim else time.time() - t0 + d.enum_time, 2))
        idn = d.cmd("ID?")
        self.info["uid"] = idn.get("UID", "-")
        self.info["fw"] = " ".join(idn["_raw"].split()[1:3])
        self.record("F03", None, "Identificazione: firmware, flash 256 KB, HSE e SYSCLK 72 MHz",
                    ok=idn.get("FLASH") == "256" and idn.get("HSE") == "1" and idn.get("SYSCLK") == "72000000",
                    note=f"UID {self.info['uid']}")
        st = d.cmd("SELFTEST")
        self.record("F04", None, "Autotest firmware", ok=st.get("RESULT") == "PASS",
                    note=" ".join(f"{k}={v}" for k, v in st.items() if k not in ("_raw", "RESULT") and v != "PASS") or "")
        m = d.cmd("MEAS?")
        self.record("F05a", int(m["V5"]) / 1000)
        self.record("F05b", int(m["VDDA"]) / 1000)
        self.record("F05c", int(m["TEMP"]) / 10)
        self.record("F06", int(d.cmd("VBUS?")["VBUS"]), "Rilevamento VBUS (PC9)", ok=d.cmd("VBUS?")["VBUS"] == "1")
        # ---- LED
        d.cmd("LED ALL 0")
        colori = {"RUN": "verde", "ERR": "rosso", "AUDIO": "giallo", "USB": "blu"}
        for name, col in colori.items():
            d.cmd(f"LED {name} 1")
            self.record(f"F07{name[0]}", None, f"LED {name} ({col}) acceso da solo",
                        ok=ins.confirm(f"Solo il LED {name} ({col}) è acceso tra RUN/ERR/AUDIO/USB", self.sim))
            d.cmd(f"LED {name} 0")
        d.cmd("LED AUTO")
        # ---- audio
        aud_cfg = self.st.get("audio", {})
        rin = float(aud_cfg.get("r_ingresso", 10000))
        src = audio.make_input(aud_cfg, self.sim, d)
        exp = audio.expected_dbv(-6, rin)
        d.cmd("MUTE 0")
        ref = {}
        for pid, ch, fl, fr in (("F08", 0, 1000, 0), ("F09", 1, 0, 1500)):
            f = fl or fr
            d.cmd(f"TONE {fl} {fr} -6")
            ins.wait(0.3, self.sim)
            x = src.capture()
            r = audio.analyze(x[ch], src.fs, f)
            ref[ch] = r["dbv_fund"]
            self.record(pid + "a", round(r["dbv_fund"] - exp, 2), note=f"{r['dbv_fund']:.2f} dBV, atteso {exp:.2f}",
                        descr=self.lim[pid + "a"]["descr"] + " (scarto dal valore atteso)")
            self.record(pid + "b", round(r["f"], 2))
            self.record(pid + "c", round(r["thdn_db"], 1))
            self.record(pid + "d", round(audio.level_at(x[1 - ch], src.fs, f) - r["dbv_fund"], 1))
        worst = 0.0
        for f in (125, 10000):
            d.cmd(f"TONE {f} {f} -6")
            ins.wait(0.3, self.sim)
            x = src.capture()
            for ch in (0, 1):
                dv = audio.analyze(x[ch], src.fs, f)["dbv_fund"] - ref[ch]
                worst = dv if abs(dv) > abs(worst) else worst
        self.record("F10", round(worst, 2), note="scarto peggiore L/R")
        d.cmd("TONE 1000 1500 -6")
        d.cmd("MUTE 1")
        ins.wait(0.3, self.sim)
        x = src.capture()
        self.record("F11", round(max(audio.analyze(c, src.fs)["dbv_band"] for c in x), 1))
        d.cmd("MUTE 0")
        d.cmd("STOP")
        ins.wait(0.3, self.sim)
        x = src.capture()
        self.record("F12", round(max(audio.analyze(c, src.fs)["dbv_band"] for c in x), 1))
        # ---- watchdog
        d.cmd("WDTEST")
        t0 = time.time()
        if self.sim:
            time.sleep(0.2)
        else:
            d.close()
            time.sleep(0.5)
            d = self.connect()
        flags = d.cmd("RST?")["FLAGS"]
        self.record("F13", round(time.time() - t0, 2), note=f"causa reset: {flags}", ok=("IWDG" in flags)
                    and time.time() - t0 <= self.lim["F13"]["max"])
        # ---- tensioni limite EN 50155
        for pid, v in (("F14", 16.8), ("F15", 30.0)):
            self.power(v, 0.3)
            i = self.psu.meas_i() * 1000
            alive = d.cmd("SELFTEST").get("RESULT") == "PASS"
            self.record(pid, round(i, 1), ok=alive and self.lim[pid]["min"] <= i <= self.lim[pid]["max"],
                        note="autotest " + ("PASS" if alive else "FAIL"))
        self.power(24.0, 0.3, 0.5)

    def fase_I(self):
        p = self.lim["_parametri"]
        ui.log("\n== I. Continuità di protezione e prove di isolamento ==")
        ui.instruct("Apparecchio SPENTO e scollegato da tutti i cavi. Coperchio montato con le 16 viti.")
        for pt in ("coperchio (zona non verniciata)", "X1 pin 4 (PE)", "ghiera di X2", "distanziale MH1 (prima della chiusura)"):
            self.record("I01", ins.measure("ohm_pe", f"Resistenza punto di terra F1 - {pt} [ohm]", self.sim),
                        note=pt)
        ui.instruct("Multimetro: misurare tra X2 pin 3 (AGND) e il punto di terra F1.")
        self.record("I02", ins.measure("mohm_r1", "Resistenza X2.3 - F1 [Mohm]", self.sim))
        ui.instruct("ATTENZIONE ALTA TENSIONE. Inserire ADP-PRI su X1 (pin 1+3 -> morsetto HV) e ADP-SEC su X2 e X3 "
                    "(tutti i pin -> ritorno), ritorno collegato anche a F1. Chiudere la protezione del banco.")
        self.record("I03", ins.measure("mohm_ir", f"Isolamento a {p['ir_vdc']} VDC dopo {p['ir_s']} s [Mohm]", self.sim))
        ia = self.record("I04", ins.measure("ma_hipot", f"Corrente a {p['hipot_vrms']} Vrms dopo {p['hipot_s']} s "
                                                        f"(rampa {p['hipot_rampa_s']} s) [mA]", self.sim))
        sc = ins.confirm("Nessuna scarica / intervento del tester durante la prova", self.sim)
        self.record("I04b", None, "Assenza di scariche durante la prova dielettrica", ok=sc and ia)
        self.record("I05", ins.measure("mohm_ir", f"Isolamento a {p['ir_vdc']} VDC dopo la prova dielettrica [Mohm]",
                                       self.sim))
        ui.instruct("Scaricare l'apparecchio (tester in posizione di scarica), rimuovere gli adattatori.")

    def fase_T(self):
        ui.log("\n== T. Prova di tenuta (decadimento di pressione) ==")
        ui.instruct("Sostituire la valvola di compensazione con il raccordo ADP-PRESS, connettori con tappi, "
                    "pressurizzare a 20 kPa, stabilizzare 30 s.")
        self.record("T01", ins.measure("kpa_leak", "Caduta di pressione in 60 s [kPa]", self.sim))
        ui.instruct("Rimuovere ADP-PRESS e rimontare la valvola di compensazione (coppia del costruttore).")
        self.record("T02", None, "Valvola di compensazione rimontata e serrata",
                    ok=ins.confirm("Valvola rimontata e serrata", self.sim))

    def fase_Z(self):
        ui.log("\n== Z. Chiusura: dati di collaudo in flash, firmware applicativo ==")
        ok_sofar = all(r["esito"] for r in self.res)
        rec = f"SN={self.a.sn};D={dt.date.today():%Y%m%d};ESITO={'OK' if ok_sofar else 'KO'};PROC=HW-AUD-004A"
        ui.instruct("Ricollegare TC-01 a X1 e TC-03 (USB) a X3.")
        self.power(24.0, 0.3)
        d = self.connect()
        d.cmd("NV " + rec)
        back = d.cmd("NV?")["_raw"].split("NV=", 1)[1]
        self.record("Z01", None, "Registrazione dati di collaudo in flash (0x0803F800)", ok=back == rec, note=rec)
        app = self.st.get("firmware_applicativo")
        if app:
            ui.instruct("Aprire il coperchio solo se J2 non è accessibile: collegare l'ST-LINK a J2.")
            ok, log = programmer.program(self.st.get("programmatore", {}), os.path.join(HERE, app), self.sim,
                                         rdp=self.a.rdp)
            self.record("Z02", None, "Programmazione firmware applicativo" + (" e protezione RDP1" if self.a.rdp else ""),
                        ok=ok, note=(log.strip().splitlines() or [""])[-1][:80])
        else:
            self.record("Z02", None, "Firmware applicativo non definito: resta il firmware di collaudo", ok=True,
                        note="da completare quando il firmware applicativo sarà disponibile")
        self.psu.output(False)

    # ------------------------------------------------------------------ sequenza
    def run(self, fasi):
        start = dt.datetime.now()
        try:
            for f in fasi:
                getattr(self, "fase_" + f)()
        except Abort as e:
            ui.log(f"\n*** Collaudo interrotto al passo {e} ***")
        except DutError as e:
            self.record("ERR", None, "Errore di comunicazione con la scheda", ok=False, note=str(e))
        finally:
            try:
                self.psu.output(False)
            except Exception:
                pass
            if self.dut:
                self.dut.close()
        return {
            "sn": self.a.sn, "operatore": self.a.operatore, "stadio": self.a.stadio, "fasi": fasi,
            "procedura": PROCEDURA, "sw": f"collaudo.py {SW_VERSION}", "stazione": self.st.get("nome", "-"),
            "psu": getattr(self.psu, "idn", "-"), "inizio": start.strftime("%Y-%m-%d %H:%M:%S"),
            "fine": dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "sim": self.sim, **self.info,
            "esito": bool(self.res) and all(r["esito"] for r in self.res), "risultati": self.res,
        }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sn", required=True, help="numero di serie del prodotto")
    ap.add_argument("--operatore", required=True)
    ap.add_argument("--stadio", choices=list(STADI), default="scheda")
    ap.add_argument("--fasi", help="sequenza di fasi esplicita, es. F,Z")
    ap.add_argument("--stazione", default=os.path.join(HERE, "stazione_esempio.json"))
    ap.add_argument("--limiti", default=os.path.join(HERE, "limiti.json"))
    ap.add_argument("--sim", action="store_true", help="scheda, strumenti e audio simulati")
    ap.add_argument("--auto", action="store_true", help="nessuna domanda all'operatore (solo con --sim)")
    ap.add_argument("--continua", dest="stop", action="store_false", help="non fermarsi al primo passo fallito")
    ap.add_argument("--rdp", action="store_true", help="attiva la protezione in lettura dopo il firmware applicativo")
    ap.add_argument("--uscita", help="cartella dei verbali")
    a = ap.parse_args(argv)
    if a.auto and not a.sim:
        ap.error("--auto è ammesso solo in simulazione")
    ui.AUTO = a.auto
    station = json.load(open(a.stazione))
    limits = json.load(open(a.limiti))
    fasi = a.fasi.split(",") if a.fasi else STADI[a.stadio]
    ui.log(f"Collaudo HW-AUD  SN {a.sn}  stadio {a.stadio}  fasi {','.join(fasi)}"
           + ("  [SIMULAZIONE]" if a.sim else ""))
    data = Collaudo(a, station, limits).run(fasi)
    out = a.uscita or os.path.join(HERE, station.get("cartella_verbali", "verbali"))
    os.makedirs(out, exist_ok=True)
    base = os.path.join(out, f"{a.sn}_{a.stadio}_{dt.datetime.now():%Y%m%d_%H%M%S}")
    report.save_json(data, base + ".json")
    report.save_pdf(data, base + ".pdf")
    ui.log(f"\nESITO: {'SUPERATO' if data['esito'] else 'NON SUPERATO'}   verbale: {base}.pdf")
    return 0 if data["esito"] else 1


if __name__ == "__main__":
    sys.exit(main())
