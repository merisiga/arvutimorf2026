#!/usr/bin/env python3

import sys
import hfst

# set up an input stream & read the transducer
tr =  hfst.HfstInputStream('./hw9_fono4.hfst').read()

k22ne = "+Sg+Par" # siia kääne
def tee(algne):
    if algne in ["teder","põder"]:
        print(algne)
        algne = algne[:-3]+"tr"
    elif algne == "kallas":    
        print(algne)
        algne = algne[:-3]+"das"
    kuidas = "+N" + k22ne
    otsi = algne + kuidas 
    tulem = tr.lookup(otsi)
    if not tulem:
        kuidas = "+N+Hypot" + k22ne
        otsi = algne + kuidas 
        tulem = tr.lookup(otsi)
    print(otsi)
    for vorm, kaal in tulem:
        tul = vorm.replace("@_EPSILON_SYMBOL_@", "")
        print("> " + tul, kaal)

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

