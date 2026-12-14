#!/usr/bin/env python3

import sys
import hfst

istr = hfst.HfstInputStream('./kt8_muundur.hfst')  
tr = istr.read()
istr.close()

VORMID = ["+N+Hypot+Sg+Gen", "+N+Hypot+Sg+Part"]

def laena(e):
    osad, arvud = [], []
    def kaevu(x):
        if isinstance(x, str):
            osad.append(x)
        elif isinstance(x, (int, float)):
            arvud.append(float(x))
        else:
            for y in x:
                kaevu(y)
    kaevu(e)
    vorm = "".join(osad).replace("@_EPSILON_SYMBOL_@", "")
    return vorm, (arvud[0] if arvud else 0.0)

def tee(algne):
    lemma = algne.lower()
    for kuidas in VORMID:
        parim = {}                      
        for e in tr.lookup(lemma + kuidas):
            vorm, kaal = laena(e)
            if vorm not in parim or kaal < parim[vorm]:
                parim[vorm] = kaal
        if not parim:
            print(f"{algne}{kuidas}\t(vastet pole)")
            continue
        for vorm, kaal in sorted(parim.items(), key=lambda p: p[1]):
            vorm = vorm[:1].upper() + vorm[1:]
            print(f"{algne}{kuidas}\t{vorm}\t{kaal}")

if __name__ == '__main__':
    for rida in sys.stdin:
        algne = rida.strip()
        if algne:
            tee(algne)
#Help on function lookup in module libhfst:
#
#lookup(self, input, **kwargs)
#    Lookup string *input*.
#    
#    Parameters
#    ----------
#    * `input` :
#        The input. A string or a pre-tokenized tuple of symbols (i.e. a tuple of strings).
#    * `kwargs` :
#        Possible parameters and their default values are: obey_flags=True,
#        max_number=-1, time_cutoff=0.0, output='tuple'
#    * `obey_flags` :
#        Whether flag diacritics are obeyed. Always True for HFST_OL(W)_TYPE transducers.
#    * `max_number` :
#        Maximum number of results returned, defaults to -1, i.e. infinity.
#    * `time_cutoff` :
#        How long the function can search for results before returning, expressed in
#        seconds. Defaults to 0.0, i.e. infinitely. Always 0.0 for transducers that are
#        not of HFST_OL(W)_TYPE.
#    * `output` :
#        Possible values are 'tuple', 'text' and 'raw', 'tuple' being the default.
#    
#    Note: This function has an efficient implementation only for optimized lookup format
#    (hfst.ImplementationType.HFST_OL_TYPE or hfst.ImplementationType.HFST_OLW_TYPE). Other formats perform the
#    lookup via composition. Consider converting the transducer to optimized lookup format
#    or to a HfstBasicTransducer. Conversion to HFST_OL(W)_TYPE might take a while but the
#    lookup is fast. Conversion to HfstBasicTransducer is quick but lookup is slower.

