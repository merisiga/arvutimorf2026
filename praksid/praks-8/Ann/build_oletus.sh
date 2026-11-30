#!/bin/bash
# Sõnamallid tundmatute sõnade oletamiseks (+Hypot).
# Käivitamine: bash build_oletus.sh

set -e

############################################################
# 1. Lexc (sõnad + sõnamallid) ja twolc (häälikureeglid)
############################################################
hfst-lexc Ann.lexc -o Ann.hfst
hfst-twolc Ann.twolc -o Ann_fono.hfst
hfst-compose-intersect -1 Ann.hfst -2 Ann_fono.hfst -o Ann_gen_toor.hfst

############################################################
# 2. Sobimatud tuletused välja (filter lubab ka +Hypot sõnu)
############################################################
printf "source blokeeri_tuletus.xfscript\n\
        define filter\n\
        read regex filter .o. @\"Ann_gen_toor.hfst\"\n\
        save Ann_gen.hfst\n\
        quit\n" | hfst-xfst

############################################################
# 3. Analüsaator: pinnakuju -> analüüs (tundmatu sõna algvorm)
############################################################
hfst-invert Ann_gen.hfst -o Ann_ana.hfst

############################################################
# 4. Liitsõnamuundur (xfst-i võimalus), mis kasutab sama lihtsõnamuundurit
#    (Ann_gen.hfst), seega ka oletatud sõnad võivad olla liitsõna osad
############################################################
printf "source liit_filter.xfscript\n\
        define filter\n\
        source liitsona_xfst.xfscript\n\
        define liitsonad\n\
        read regex filter .o. liitsonad\n\
        save Ann_liit_oletus.hfst\n\
        quit\n" | hfst-xfst

############################################################
# 5. Testid
############################################################
# generaator: analüüs -> pinnakuju (kas twolc-i reeglid töötavad oletatud sõnadel?)
hfst-lookup Ann_gen.hfst < oletus_gen_test.txt
# analüsaator: tundmatu sõna -> mis võiks olla algvorm ja kääne
hfst-lookup Ann_ana.hfst < oletus_ana_test.txt
# liitsõnad oletatud sõnadega
hfst-lookup Ann_liit_oletus.hfst < oletus_liit_test.txt

