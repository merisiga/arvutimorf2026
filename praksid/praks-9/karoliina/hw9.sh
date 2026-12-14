#!/bin/sh

hfst-lexc -f openfst-tropical hw9.lexc > hw9.hfst
hfst-twolc hw9.twolc > hw9_fono.compose.hfst

hfst-compose-intersect hw9.hfst hw9_fono.compose.hfst > hw9_fono2.hfst

# lihtsona muundur
printf "source hw9.xfscript\n\
        define fst\n\
        read regex fst .o. @\"hw9_fono2.hfst\"\n\
        save hw9_fono_liht.hfst\n\
        quit\n" | hfst-xfst


# liitsona muundur
printf "source hw9_liide.xfscript\n\
        define fst\n\
        read regex fst .o. [[@\"hw9_fono_liht.hfst\"]+]\n\
        save hw9_fono4.hfst\n\
        quit\n" | hfst-xfst

# teen analüseerija (genereerija asemel)
hfst-invert hw9_fono4.hfst -o hw9_otsing.hfst

# teen analüseerija (genereerija asemel)
#hfst-invert hw9_fono2.hfst -o hw9_otsing.hfst # ilma liitsõnadeta

# hfst-fst2strings hw9_fono2.hfst > hw9.strings -L 200 | grep Hypot
