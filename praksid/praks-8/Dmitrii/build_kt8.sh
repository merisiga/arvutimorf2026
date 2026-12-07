#!/bin/sh
set -e

hfst-twolc astmed.twolc -o astmed.hfst
hfst-lexc kt8.lexc -o kt8_lex.hfst
hfst-compose-intersect -1 kt8_lex.hfst -2 astmed.hfst -o kt8_muundur.hfst
hfst-invert kt8_muundur.hfst -o kt8_ana.hfst

printf "liige\nliikme\nliiget\nliikmed\nliikmete\nliikmeid\nliikmesse\nliikmegi\n" | hfst-lookup -q kt8_ana.hfst

printf "hupp\nhupi\nkass\nkassi\nõpiku\naastat\n" | hfst-lookup -q kt8_ana.hfst