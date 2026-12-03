"""Collegamento con la scheda in prova (DUT): firmware di collaudo via porta seriale virtuale USB,
oppure simulatore (firmware compilato per PC, `make sim`)."""
import os
import subprocess
import time

USB_VID, USB_PID = 0x0483, 0x5740


class DutError(Exception):
    pass


class _Base:
    def cmd(self, line, timeout=2.0):
        """Invia un comando e ritorna il dizionario dei campi KEY=VAL della risposta OK."""
        self._write(line + "\n")
        resp = self._readline(timeout)
        if resp is None:
            raise DutError(f"nessuna risposta a '{line}'")
        if not resp.startswith("OK"):
            raise DutError(f"'{line}' -> {resp}")
        out = {"_raw": resp}
        for tok in resp.split()[1:]:
            if "=" in tok:
                k, v = tok.split("=", 1)
                out[k] = v
        return out


class SerialDut(_Base):
    def __init__(self, port=None, timeout_enum=8.0):
        import serial
        import serial.tools.list_ports as lp
        t0 = time.time()
        while port is None:
            for p in lp.comports():
                if p.vid == USB_VID and p.pid == USB_PID:
                    port = p.device
                    self.usb_serial = p.serial_number
                    break
            if port is None:
                if time.time() - t0 > timeout_enum:
                    raise DutError("dispositivo USB 0483:5740 non trovato (enumerazione fallita)")
                time.sleep(0.2)
        self.enum_time = time.time() - t0
        self.port = port
        self.ser = serial.Serial(port, 115200, timeout=0.1)
        self.ser.reset_input_buffer()

    def _write(self, s):
        self.ser.write(s.encode())

    def _readline(self, timeout):
        t0, buf = time.time(), b""
        while time.time() - t0 < timeout:
            buf += self.ser.read(256)
            if b"\n" in buf:
                return buf.split(b"\n", 1)[0].decode(errors="replace").strip()
        return None

    def close(self):
        try:
            self.ser.close()
        except Exception:
            pass


class SimDut(_Base):
    """Avvia build/hwaud_fwsim: stesso interprete di comandi del firmware, su PC."""

    def __init__(self, exe=None):
        exe = exe or os.path.join(os.path.dirname(__file__), "..", "firmware", "build", "hwaud_fwsim")
        if not os.path.exists(exe):
            raise DutError(f"simulatore non trovato: {exe} (eseguire 'make sim' in firmware/)")
        self.p = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                  text=True, bufsize=1)
        self.port = "SIM"
        self.enum_time = 0.4
        self.usb_serial = None

    def _write(self, s):
        self.p.stdin.write(s)
        self.p.stdin.flush()

    def _readline(self, timeout):
        ln = self.p.stdout.readline()
        return ln.strip() if ln else None

    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(2)
        except Exception:
            self.p.kill()
