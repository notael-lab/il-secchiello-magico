"""Verifica il generatore di toni del firmware: frequenza, livello e distorsione del buffer a 16 bit."""
import subprocess
import sys

import numpy as np

FS, N = 46875, 375


def run(fl, fr, db):
    out = subprocess.run(["build/tone_dump", str(fl), str(fr), str(db)], capture_output=True, text=True, check=True)
    return np.array([[int(v) for v in ln.split()] for ln in out.stdout.splitlines()], float).T / 32768.0


def analyze(x, f):
    X = np.fft.rfft(np.tile(x, 8))          # periodico: nessuna finestra necessaria
    k = round(f * N * 8 / FS)
    p = np.abs(X) ** 2
    fund = p[k]
    rest = p[1:].sum() - fund
    return 10 * np.log10(rest / fund), 20 * np.log10(np.abs(X[k]) * 2 / (8 * N))


ok = True
for fl, fr, db in ((1000, 1500, -6), (125, 10000, 0), (20000, 0, -20)):
    L, R = run(fl, fr, db)
    for name, x, f in (("L", L, fl), ("R", R, fr)):
        if not f:
            ok &= np.max(np.abs(x)) == 0
            continue
        thd, peak_db = analyze(x, f)
        good = thd < -88 - db and abs(peak_db - db) < 0.05   # limite di quantizzazione a 16 bit
        ok &= good
        print(f"{name} {f:5d} Hz {db:4d} dBFS: picco {peak_db:7.3f} dBFS  THD+N {thd:6.1f} dB  {'OK' if good else 'NO'}")
bad = subprocess.run(["build/tone_dump", "1001", "0", "-6"]).returncode
ok &= bad == 1
print("frequenza non ammessa rifiutata:", bad == 1)
sys.exit(0 if ok else 1)
