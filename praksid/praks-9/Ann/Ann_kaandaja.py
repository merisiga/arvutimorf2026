#!/usr/bin/env python3
# Sõna ainsuse omastav ja osastav oma muunduriga.
# Kasutamine: python3 ann_kaandaja.py pere.txt     või     echo tuba | python3 ann_kaandaja.py

import fileinput
import hfst

# generaator: analüüs -> vorm; analüsaator: sama muundur ümber pööratud (vorm -> analüüs)
gen = hfst.HfstInputStream('Ann_liit_oletus.hfst').read()
ana = hfst.HfstTransducer(gen)
ana.invert()
# gen.convert(hfst.ImplementationType.HFST_OL_TYPE)   # kui otsing on aeglane, võta need kaks rida
# ana.convert(hfst.ImplementationType.HFST_OL_TYPE)   # kommentaarist välja


def otsi(tr, sisend):
    return [vorm.replace("@_EPSILON_SYMBOL_@", "") for vorm, kaal in tr.lookup(sisend)]


def kaanda(sona):
    # kõik analüüsid, mis lõpevad ainsuse nimetavaga
    analyysid = [a for a in otsi(ana, sona) if a.endswith("+Sg+Nom")]
    if not analyysid:
        return None
    # parim on see, kus on vähem oletatud ja liitsõna osi
    hind = lambda a: (a.count("+Hypot"), a.count("#"), a.count("+Hypot2"))
    parim = min(hind(a) for a in analyysid)
    analyysid = [a for a in analyysid if hind(a) == parim]
    # nimetav asendatakse omastava ja osastavaga ning genereeritakse
    tulem = {}
    for nimi, silt in [("omastav", "+Sg+Gen"), ("osastav", "+Sg+Par")]:
        tulem[nimi] = set()
        for a in analyysid:
            tulem[nimi].update(otsi(gen, a[:-len("+Sg+Nom")] + silt))
    return tulem


for rida in fileinput.input(openhook=fileinput.hook_encoded("utf-8")):
    sona = rida.strip()
    if not sona:
        continue
    tulem = kaanda(sona)
    if tulem is None and sona != sona.lower():
        # suure algustähega sõna (perekonnanimi): oleta väikeste tähtedega, siis pane suur täht tagasi
        tulem = kaanda(sona.lower())
        if tulem:
            tulem = {k: {v[:1].upper() + v[1:] for v in vs} for k, vs in tulem.items()}
    if tulem is None:
        print(sona, "-", "-", sep="\t")
    else:
        print(sona, "/".join(sorted(tulem["omastav"])) or "-", "/".join(sorted(tulem["osastav"])) or "-", sep="\t")
