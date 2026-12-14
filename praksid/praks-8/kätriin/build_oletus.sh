
hfst-lexc grup_reeglid_praks8.lexc > grup_reeglid.hfst

# rakendame talle piiranguid
printf "source liitsona_filter.xfscript\n\
        define filter\n\
        read regex filter .o. @\"grup_reeglid.hfst\"\n\
        save piiratud_reeglid.hfst\n\
        quit\n" | hfst-xfst


hfst-twolc kodut8_fono.twolc > grup_reeglid.compose.hfst

hfst-compose-intersect piiratud_reeglid.hfst grup_reeglid.compose.hfst > praks8_lopp.hfst

hfst-invert praks8_lopp.hfst -o praks8_oletus.hfst

#hfst-fst2strings -L 150 praks8_lopp.hfst > praks8_lopp.strings
hfst-lookup praks8_lopp.hfst < oletus_test.txt

hfst-lookup praks8_oletus.hfst < oletus_ana_test.txt
