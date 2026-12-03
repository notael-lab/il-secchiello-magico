"""Verifica dell'analisi audio con segnali sintetici: python3 test_audio.py
Il limite inferiore di misura di THD+N è circa -88 dB (dispersione della finestra Blackman-Harris)."""
import numpy as np

import audio

fs, n = 48000, 32768
t = np.arange(n) / fs
rng = np.random.default_rng(0)
ok = True
for f, vrms, h2_db, noise_dbv in ((1000, 1.0, -80, -110), (125, 0.5, -60, -100), (10000, 1.0, -90, -105)):
    x = vrms * np.sqrt(2) * (np.sin(2 * np.pi * f * t + 0.3) + 10 ** (h2_db / 20) * np.sin(2 * np.pi * 2 * f * t))
    x += rng.normal(0, 10 ** (noise_dbv / 20), n)
    r = audio.analyze(x, fs, f)
    exp_thdn = 10 * np.log10(10 ** (h2_db / 10) + 10 ** (noise_dbv / 10) * (19980 / 24000) / vrms ** 2)
    good = abs(r["v_fund"] - vrms) / vrms < 0.002 and abs(r["f"] - f) < 0.2 and (abs(r["thdn_db"] - exp_thdn) < 1.0 or (exp_thdn < -85 and r["thdn_db"] < -85))
    ok &= good
    print(f"{f:6d} Hz: V {r['v_fund']:.4f} (atteso {vrms}), f {r['f']:.2f}, THD+N {r['thdn_db']:.1f} dB "
          f"(atteso {exp_thdn:.1f})  {'OK' if good else 'NO'}")
x = rng.normal(0, 10 ** (-100 / 20), n)
r = audio.analyze(x, fs)
good = abs(r["dbv_band"] - (-100 + 10 * np.log10(19980 / 24000))) < 0.5
ok &= good
print(f"rumore: {r['dbv_band']:.1f} dBV  {'OK' if good else 'NO'}")
raise SystemExit(0 if ok else 1)
