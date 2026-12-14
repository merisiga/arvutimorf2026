#!/usr/bin/env python3

import sys
import hfst

# set up an input stream & read the transducer
tr =  hfst.HfstInputStream('./hw9_fono2.hfst').read()

def tee(algne):
    kuidas = "+N+Hypot+Sg+Gen"
    otsi = algne + kuidas
    tulem = tr.lookup(otsi)
    if not tulem:
        print(algne)

if __name__ == '__main__':
    for rida in sys.stdin:
        algne = rida.strip()
        if algne:
            tee(algne)  
