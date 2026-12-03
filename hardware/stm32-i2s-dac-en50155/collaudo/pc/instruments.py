"""Strumenti della stazione di collaudo.

- Alimentatore: SCPI (TCP porta 5025 o seriale) con i comandi comuni VOLT, CURR, OUTP, MEAS:VOLT?, MEAS:CURR?;
  oppure 'manuale' (l'operatore imposta e legge lo strumento) o 'sim'.
- Misure manuali (multimetro, tester di isolamento, rigidità dielettrica, tenuta): il valore letto sullo
  strumento viene inserito dall'operatore; in simulazione è generato."""
import random
import socket
import time

import ui


class ScpiPsu:
    def __init__(self, address, channel=None):
        self.address = address
        self.ch = channel
        if address.startswith("tcp:"):
            host, _, port = address[4:].partition(":")
            self.sock = socket.create_connection((host, int(port or 5025)), timeout=3)
            self.ser = None
        else:
            import serial
            self.ser = serial.Serial(address.replace("serial:", ""), 9600, timeout=1)
            self.sock = None
        if self.ch:
            self.write(f"INST:NSEL {self.ch}")
        self.idn = self.query("*IDN?")

    def write(self, s):
        data = (s + "\n").encode()
        if self.sock:
            self.sock.sendall(data)
        else:
            self.ser.write(data)

    def query(self, s):
        self.write(s)
        if self.sock:
            buf = b""
            while not buf.endswith(b"\n"):
                buf += self.sock.recv(256)
            return buf.decode().strip()
        return self.ser.readline().decode().strip()

    def set(self, volt, ilim):
        self.write(f"VOLT {volt:.3f}")
        self.write(f"CURR {ilim:.3f}")

    def output(self, on):
        self.write("OUTP ON" if on else "OUTP OFF")

    def meas_i(self):
        return float(self.query("MEAS:CURR?"))

    def meas_v(self):
        return float(self.query("MEAS:VOLT?"))


class ManualPsu:
    idn = "alimentatore manuale"

    def __init__(self):
        self.v = 0.0

    def set(self, volt, ilim):
        self.v = volt
        ui.instruct(f"Impostare l'alimentatore a {volt:.1f} V, limite di corrente {ilim * 1000:.0f} mA.")

    def output(self, on):
        ui.instruct("Accendere l'uscita dell'alimentatore." if on else "Spegnere l'uscita dell'alimentatore.")

    def meas_i(self):
        return ui.ask_float("Corrente letta sull'alimentatore [mA]") / 1000.0

    def meas_v(self):
        return ui.ask_float("Tensione letta sull'alimentatore [V]")


class SimPsu:
    idn = "SIM,PSU"

    def __init__(self):
        self.v, self.on = 0.0, False

    def set(self, volt, ilim):
        self.v = volt

    def output(self, on):
        self.on = on

    def meas_i(self):
        if not self.on:
            return 0.0
        p = 0.55 + 0.02 * random.random()          # W assorbiti (stima del progetto)
        return p / max(self.v, 1) + 0.0025 * self.v / 24 + 0.002   # + LED D4 e no-load DC/DC

    def meas_v(self):
        return self.v if self.on else 0.0


def make_psu(cfg, sim):
    if sim:
        return SimPsu()
    t = cfg.get("tipo", "manuale")
    if t == "scpi":
        return ScpiPsu(cfg["indirizzo"], cfg.get("canale"))
    return ManualPsu()


# ---------------------------------------------------------------------- misure manuali / simulate
SIM_VALUES = {
    "ohm_pe": lambda: random.uniform(0.008, 0.03),
    "mohm_r1": lambda: random.uniform(0.993, 1.008),
    "mohm_ir": lambda: random.uniform(800, 5000),
    "ma_hipot": lambda: random.uniform(1.45, 1.75),
    "kpa_leak": lambda: random.uniform(0.05, 0.2),
    "v_tp5": lambda: random.uniform(23.3, 23.6),
    "v_tp1": lambda: random.uniform(4.98, 5.03),
    "v_tp2": lambda: random.uniform(3.28, 3.32),
    "v_tp3": lambda: random.uniform(3.28, 3.32),
    "ohm_short": lambda: random.uniform(200, 2000),
}


def measure(kind, prompt, sim):
    if sim:
        v = SIM_VALUES[kind]()
        ui.log(f"   [sim] {prompt}: {v:.4g}")
        return v
    return ui.ask_float(prompt)


def confirm(prompt, sim):
    if sim:
        ui.log(f"   [sim] {prompt}: SI")
        return True
    return ui.ask_yes_no(prompt)


def wait(s, sim):
    time.sleep(min(s, 0.05) if sim else s)
