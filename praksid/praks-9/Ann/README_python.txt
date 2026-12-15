Ann - muunduri kasutamine pythoni programmi seest
 
 
Failid:
ann_kaandaja.py       pythoni programm
perenimed.txt/pere.txt             näidissõnad (üks sõna rea kohta)
Ann.lexc       muundurile lisatud uued mallid (kaashäälikulõpulised sõnad, -e lõpp, ühe konsonandi järel -i/-u)
build_oletus.sh       muunduri (Ann_liit_oletus.hfst) tegemine
 

Kuidas programm töötab:
1. Muundur on generaator (analüüs -> vorm). Programm teeb sellest koopia ja pöörab selle ümber
   analüsaatoriks (vorm -> analüüs).
2. Sõna analüüsitakse. Analüüsiks võib olla tuntud sõna, mallist oletatud sõna (+Hypot), liitsõna (#)
   või tuletis (+Der/...). Mõnel sõnal on mitu analüüsi.
3. Valitakse parimad analüüsid: esmalt need, kus on vähem oletatud osi, siis need, kus on vähem
   liitsõna osi. Nii saab tuntud sõna ainult oma tavalise käänamise, mitte lisaks oletusi.
4. Analüüsi lõpus olev +Sg+Nom asendatakse +Sg+Gen ja +Sg+Par vastu ja vormid genereeritakse.
   Nii töötab sama kood tuntud, oletatud, tuletatud ja liitsõnadega.
5. Kui sõna on sisestatud suure algustähega ja seda ei leita, proovitakse väikese algustähega.
 
Perekonnanimed (pere.txt, perenimed.txt):
- Suure algustähega sõna (Kalda) proovitakse esmalt sellisena; kui muundur seda ei tunne, oletatakse
  väikese algustähega kuju ja vormidele pannakse suur algustäht tagasi (Kalda, Kaldat).
- Lisasin mallid venekeelsetele perekonnanimedele: -ov/-ev/-in (Ivanov - Ivanovi - Ivanovit) ja
  -ova/-eva/-ina (Ivanova - Ivanova - Ivanovat). Samuti -e lõpp kaashäälikuühendi järel (Tamme, Järve).
- Kaashäälikulõpulised sõnad saavad jämeda malli märgi +Hypot2 (täpsemad mallid +Hypot). Programm eelistab täpsemaid oletusi, nii et Ivanov annab ainult Ivanovi ja Ivanovit, mitte lisaks Ivanova, Ivanovu jne.
  Filtrid (blokeeri_tuletus.xfscript ja liit_filter.xfscript) lubavad mõlemat märki.
 
