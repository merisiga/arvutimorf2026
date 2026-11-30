Ann - sõnamallid tundmatute sõnade oletamiseks
 
 
Failid:
Ann.lexc            Ann.lexc + Definitions (C, V, L), +Hypot ja LEXICON Oletused
Ann.twolc                  häälikureeglid (muutmata)
blokeeri_tuletus.xfscript  tuletusfilter, nüüd lubab sildi +Hypot (nt N+Hypot+Der/m)
liit_filter.xfscript, liitsona_xfst.xfscript   liitsõna (varasemast ülesandest, filter lubab +Hypot)
build_oletus.sh            käsud, millega kõik valmis tehakse
oletus_gen_test.txt, oletus_ana_test.txt, oletus_liit_test.txt   testsisendid
 
Kuidas Ann_oletus.lexc on tehtud:
- Häälikuklassid on jaotises Definitions (C, V, L), Multichar_Symbols alla lisasin +Hypot.
- LEXICON Root sai uue rea "Oletused ;" ja uus LEXICON Oletused sisaldab mallid, nt
    < L* V [g:"G1"|b:"B1"|d:"D1"] a "+N":0 "+Hypot":0 > tüüp_kpt ;
  Mall kirjeldab sõna kuju, "+N":0 ja "+Hypot":0 lisavad analüüsi sildid ja jätkuleksikon on
  sama, mida kasutavad tavalised sõnad. Astmevahelduslikes mallides on nõrk konsonant paarina
  (b:"B1"), nagu tavalises lexc kirjes tuB1a, seega twolc-i reeglid töötavad samamoodi.
- Tuletus ja liitsõnad töötavad, sest mallid suunavad samadesse jätkuleksikonidesse (sg_gen_jt,
  GI_OPTIONAL jt) ja liitsõnamuundur kasutab sama lihtsõnamuundurit (Ann_gen.hfst).
 
Mallid:
tüüp_ema     -a/-o lõpp                       pesa, saba
tüüp_u       kaashäälikuühend + i/u           veski, ohutu
tüüp_idee    pikk täishäälik lõpus            idee, luu, maa, töö
tüüp_redel   -el/-er lõpp                     redel, pudel
tüüp_vidin   -in lõpp                         vidin, kihin
tüüp_lik     -lik omadussõna                  õnnelik
tüüp_kpt     VgA, VbA, VdA                    tuba, sõda, nägu
tüüp_kk/pp/tt  topeltkonsonant                lukk, kapp, latt
 
