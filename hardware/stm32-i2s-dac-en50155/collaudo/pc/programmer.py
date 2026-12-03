"""Programmazione via SWD (connettore J2) con OpenOCD o STM32CubeProgrammer."""
import hashlib
import os
import shutil
import subprocess


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def program(cfg, image, sim=False, rdp=False):
    """Programma e verifica `image` (.elf/.hex). Cancella solo i settori usati: la pagina dati di collaudo
    (0x0803F800) non viene toccata. Ritorna (ok, log)."""
    if not os.path.exists(image):
        return False, f"immagine non trovata: {image}"
    if sim:
        return True, f"[sim] programmazione di {os.path.basename(image)} simulata"
    tool = cfg.get("tipo", "openocd")
    if tool == "openocd":
        exe = shutil.which(cfg.get("eseguibile", "openocd"))
        cmd = [exe, "-f", cfg.get("interfaccia", "interface/stlink.cfg"), "-f", "target/stm32f1x.cfg",
               "-c", "adapter speed 1000",
               "-c", f"program {{{image}}} verify reset" + (" exit" if not rdp else ""),
               ] + (["-c", "reset halt", "-c", "stm32f1x lock 0", "-c", "reset run", "-c", "exit"] if rdp else [])
    else:
        exe = shutil.which(cfg.get("eseguibile", "STM32_Programmer_CLI"))
        cmd = [exe, "-c", "port=SWD", "freq=1000", "-w", image, "-v"] + (["-ob", "RDP=0xBB"] if rdp else []) + ["-rst"]
    if not exe:
        return False, f"programmatore '{tool}' non trovato nel PATH"
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    log = p.stdout + p.stderr
    ok = p.returncode == 0 and ("Verified OK" in log or "verified" in log.lower() or "Download verified" in log)
    return ok, log
