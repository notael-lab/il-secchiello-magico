"""Acquisizione dell'uscita audio (scheda audio di misura) e analisi FFT: livello, frequenza, THD+N, diafonia."""
import numpy as np

DAC_FS_VRMS = 2.1          # PCM5102A: 2,1 Vrms a 0 dBFS
R_SERIES = 470.0           # R36 / R37


def _bh4(n):
    a = (0.35875, 0.48829, 0.14128, 0.01168)
    k = np.arange(n) / (n - 1)
    return a[0] - a[1] * np.cos(2 * np.pi * k) + a[2] * np.cos(4 * np.pi * k) - a[3] * np.cos(6 * np.pi * k)


def analyze(x, fs, f0=None, band=(20.0, 20000.0), lobe=6):
    """x in volt. Ritorna dict: rms_band (V), dbv_band, f (Hz), v_fund (V), dbv_fund, thdn_db."""
    x = np.asarray(x, float) - np.mean(x)
    n = len(x)
    w = _bh4(n)
    X = np.fft.rfft(x * w)
    p = 2.0 * np.abs(X) ** 2 / (n * np.sum(w ** 2))     # potenza per bin (V^2), somma = valore quadratico medio
    fr = np.arange(len(p)) * fs / n
    inb = (fr >= band[0]) & (fr <= band[1])
    tot = p[inb].sum()
    out = {"rms_band": float(np.sqrt(tot)), "dbv_band": float(10 * np.log10(tot + 1e-30))}
    if f0:
        k0 = int(round(f0 * n / fs))
        lo, hi = max(k0 - int(0.05 * k0) - lobe, 1), min(k0 + int(0.05 * k0) + lobe, len(p) - 1)
        kp = lo + int(np.argmax(p[lo:hi + 1]))
        sl = slice(max(kp - lobe, 1), kp + lobe + 1)
        pf = p[sl].sum()
        out["f"] = float(np.sum(fr[sl] * p[sl]) / pf) if pf > 0 else 0.0
        out["v_fund"] = float(np.sqrt(pf))
        out["dbv_fund"] = float(10 * np.log10(pf + 1e-30))
        out["thdn_db"] = float(10 * np.log10(max(tot - pf, 1e-30) / max(pf, 1e-30)))
        out["k"] = kp
    return out


def level_at(x, fs, f, lobe=6):
    """Livello (dBV) alla frequenza f (per la diafonia)."""
    x = np.asarray(x, float) - np.mean(x)
    n = len(x)
    w = _bh4(n)
    X = np.fft.rfft(x * w)
    p = 2.0 * np.abs(X) ** 2 / (n * np.sum(w ** 2))
    k = int(round(f * n / fs))
    return float(10 * np.log10(p[max(k - lobe, 1):k + lobe + 1].sum() + 1e-30))


def expected_dbv(level_dbfs, r_in):
    return 20 * np.log10(DAC_FS_VRMS * 10 ** (level_dbfs / 20) * r_in / (r_in + R_SERIES))


class SoundcardInput:
    """Ingresso stereo della scheda audio di misura (libreria sounddevice)."""

    def __init__(self, cfg):
        import sounddevice as sd
        self.sd = sd
        self.fs = int(cfg.get("fs", 48000))
        self.dev = cfg.get("dispositivo")
        self.cal = cfg.get("vrms_fs", [1.0, 1.0])       # Vrms che producono un'onda sinusoidale a fondo scala
        self.n = int(cfg.get("campioni", 32768))

    def capture(self):
        x = self.sd.rec(self.n + 4096, samplerate=self.fs, channels=2, device=self.dev, dtype="float64")
        self.sd.wait()
        x = x[4096:]                                    # scarta l'assestamento iniziale
        # fondo scala digitale 1.0 picco = cal Vrms * sqrt(2)
        return [x[:, i] * self.cal[i] * np.sqrt(2) for i in range(2)]


class SimInput:
    """Genera il segnale atteso dalla scheda in base allo stato del firmware (TONE?)."""

    def __init__(self, cfg, dut):
        self.fs = int(cfg.get("fs", 48000))
        self.n = int(cfg.get("campioni", 32768))
        self.r_in = float(cfg.get("r_ingresso", 10000))
        self.dut = dut
        self.rng = np.random.default_rng(1)

    def capture(self):
        st = self.dut.cmd("TONE?")
        t = np.arange(self.n) / self.fs
        out = []
        for ch, f in ((0, int(st["FL"])), (1, int(st["FR"]))):
            x = self.rng.normal(0, 10 ** (-102 / 20), self.n)        # rumore -102 dBV
            other = int(st["FR"]) if ch == 0 else int(st["FL"])
            if st["MUTE"] == "0":
                for ff, g in ((f, 1.0), (other, 10 ** (-105 / 20))):   # diafonia -105 dB
                    if ff:
                        a = DAC_FS_VRMS * 10 ** (int(st["LEVEL"]) / 20) * self.r_in / (self.r_in + R_SERIES)
                        a *= 10 ** (-0.05 * (ff / 10000) ** 2 / 20)    # leggero calo in alta frequenza
                        ph = self.rng.uniform(0, 2 * np.pi)
                        x += g * a * np.sqrt(2) * (np.sin(2 * np.pi * ff * t + ph)
                                                   + 10 ** (-98 / 20) * np.sin(2 * np.pi * 2 * ff * t))
            out.append(x)
        return out


def make_input(cfg, sim, dut):
    return SimInput(cfg, dut) if sim else SoundcardInput(cfg)
