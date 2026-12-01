"""Genera il layout PCB: routing, DRC, scheda EAGLE (.brd per Altium), anteprima PDF.
Uso:  python3 build_pcb.py            (routing completo, alcuni minuti)
      python3 build_pcb.py --reuse    (riusa il routing salvato in *_routing.json)"""
import json
import os
import sys

import design as D
import pcb_board as B
import pcb_drc
import pcb_out
import pcb_route as R

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "STM32_I2S_DAC_EN50155"
JSON = os.path.join(OUT, f"{BASE}_routing.json")


def save(res):
    data = {"tracks": [dict(net=t.net, layer=t.layer, width=t.width, pts=[[round(x, 4), round(y, 4)] for x, y in t.pts])
                       for t in res.tracks],
            "vias": [dict(net=v.net, x=round(v.x, 4), y=round(v.y, 4), d=v.d, drill=v.drill) for v in res.vias]}
    with open(JSON, "w") as fh:
        json.dump(data, fh, indent=0)


def load():
    data = json.load(open(JSON))
    res = R.Result()
    res.tracks = [R.Track([tuple(p) for p in t["pts"]], t["layer"], t["net"], t["width"]) for t in data["tracks"]]
    res.vias = [R.Via(v["x"], v["y"], v["net"], v["d"], v["drill"]) for v in data["vias"]]
    return res


def main():
    errs = B.placement_errors()
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    if "--reuse" in sys.argv and os.path.exists(JSON):
        res = load()
    else:
        res, _ = R.route_all()
        save(res)
    rep, pl = pcb_drc.drc(res)
    for k in ("clearance", "domain", "unconnected", "edge"):
        print(f"DRC {k}: {len(rep[k])}")
        for e in rep[k][:20]:
            print("   ", e)
    st = pcb_drc.stats(res)
    title = f"{D.PROJECT} - PCB 100x100 4 layer"
    pcb_out.export_brd(res, os.path.join(OUT, f"{BASE}.brd"), title)
    meta = dict(project=D.PROJECT, docno=D.DOCNO.replace("001", "002"), rev=D.REV, date="2026-12-01",
                title=title, subject="Anteprima layout PCB")
    pcb_out.make_pdf(res, rep, pl, st, os.path.join(OUT, f"{BASE}_PCB.pdf"), meta)
    print("statistiche:", st)


if __name__ == "__main__":
    main()
