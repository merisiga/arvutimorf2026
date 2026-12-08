#!/bin/sh

hfst-lexc -f openfst-tropical hw8.lexc > hw8.hfst
hfst-twolc hw8.twolc > hw8_fono.compose.hfst

hfst-compose-intersect hw8.hfst hw8_fono.compose.hfst > hw8_fono2.hfst

# lihtsona muundur
printf "source hw8.xfscript\n\
        define fst\n\
        read regex fst .o. @\"hw8_fono2.hfst\"\n\
        save hw8_fono_liht.hfst\n\
        quit\n" | hfst-xfst


# liitsona muundur
printf "source hw8_liide.xfscript\n\
        define fst\n\
        read regex fst .o. [[@\"hw8_fono_liht.hfst\"]+]\n\
        save hw8_fono4.hfst\n\
        quit\n" | hfst-xfst

# teen analüseerija (genereerija asemel)
hfst-invert hw8_fono4.hfst -o hw8_otsing.hfst

# hfst-fst2strings hw8_fono4.hfst > hw8.strings -L 200 | grep Hypot
