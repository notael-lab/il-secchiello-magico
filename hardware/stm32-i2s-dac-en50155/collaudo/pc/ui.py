"""Interazione con l'operatore (console)."""
import sys

AUTO = False


def log(s=""):
    print(s, flush=True)


def instruct(s):
    if AUTO:
        log(f"   [istruzione] {s}")
        return
    input(f"\n>>> {s}\n    Premere INVIO per continuare... ")


def ask_yes_no(s):
    while True:
        a = input(f"\n??? {s} [s/n]: ").strip().lower()
        if a in ("s", "si", "y"):
            return True
        if a in ("n", "no"):
            return False


def ask_float(s):
    while True:
        a = input(f"\n### {s}: ").strip().replace(",", ".")
        try:
            return float(a)
        except ValueError:
            print("valore non valido", file=sys.stderr)
