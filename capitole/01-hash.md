# Capitolul 01 — Hash: amprenta datelor

## Analogie simplă: amprenta și vopseaua magică

Imaginează-ți că ai o cutie cu vopsea magică. Bagi în ea un obiect — o scrisoare, o poză, o carte întreagă —, amesteci bine, și scoți o
singură pată de culoare, mereu de aceeași mărime, indiferent cât de mare a fost obiectul.

Pata are trei proprietăți ciudate și foarte utile:

1. **Același obiect dă mereu aceeași pată.** Bagi scrisoarea azi, bagi aceeași scrisoare mâine: aceeași culoare.
2. **O schimbare minusculă schimbă pata complet.** Schimbi o singură literă în scrisoare și pata devine cu totul altă culoare, fără nicio
   asemănare cu prima.
3. **Din pată nu poți reconstrui obiectul.** Oricât te-ai uita la culoare, nu afli ce scria în scrisoare.

Pata de vopsea e **hash-ul**. Obiectul e mesajul. Cutia cu vopsea e **funcția hash**.

O altă analogie, poate mai cunoscută: amprenta digitală. Amprenta e scurtă, te ajută să recunoști omul și să verifici dacă e același om, dar
din amprentă nu poți reconstrui omul.

## Cum funcționează de fapt

O **funcție hash criptografică** primește date de orice lungime — un cuvânt, un fișier de un gigabyte — și produce un rezultat de lungime
fixă, numit **hash**, **digest** (în engleză *digest* înseamnă „rezumat”, ca rezumatul unei cărți) sau **amprentă**.

```text
SHA-256("salut") = ec9c3a34... (64 de caractere hexazecimale)
SHA-256("Salut") = 75c4ec03... (complet diferit!)
SHA-256(un film întreg) = tot 64 de caractere hexazecimale
```

Ca să fie bună pentru criptografie, o funcție hash trebuie să aibă trei proprietăți:

1. **Rezistență la preimagine** (*preimage resistance*): dat fiind un hash, e imposibil practic să găsești un mesaj care produce acel hash.
   Adică din pată nu refaci obiectul.
2. **Rezistență la a doua preimagine** (*second preimage resistance*): dat fiind un mesaj și hash-ul lui, e imposibil practic să găsești alt
   mesaj cu același hash.
3. **Rezistență la coliziuni** (*collision resistance*): e imposibil practic să găsești *oricare* două mesaje diferite cu același hash.
   Despre coliziuni vorbim mai jos.

„Imposibil practic” înseamnă: nu e matematic imposibil, dar ar dura atât de mult încât nimeni nu o poate face în lumea reală.

La ce folosește un hash?

- **Verificarea integrității:** descarci un fișier, calculezi hash-ul, îl compari cu hash-ul publicat de autor. Dacă se potrivesc, fișierul
  nu a fost modificat sau corupt.
- **Stocarea parolelor:** site-ul nu stochează parola ta, ci hash-ul ei. Când te loghezi, calculează hash-ul parolei introduse și compară.
  (Cu niște detalii importante — salt, funcții lente — explicate mai jos.)
- **Semnături digitale și alte construcții** din capitolele următoare, unde hash-ul e o piesă de bază.

## Efectul de avalanșă

### Ce înseamnă numele

În engleză: *avalanche effect*, „efectul de avalanșă”. O avalanșă pornește de la o bulă mică de zăpadă și ajunge să miște tot muntele. La
fel aici: o schimbare mică la intrare produce o schimbare uriașă la ieșire.

### Cum merge

Schimbi un singur bit din mesaj — de exemplu, o literă mică devine literă mare — și aproximativ jumătate din biții hash-ului se schimbă,
aparent aleatoriu.

```text
SHA-256("salut")  = ec9c3a34e7...
SHA-256("salut!") = 1bfdc23d3e...   (niciun pic asemănător)
```

Asta e intenționat. Dacă hash-urile mesajelor asemănătoare ar fi asemănătoare, un atacator ar putea ghici mesajul pas cu pas, ca la jocul
„cald–rece”. Cu avalanșa, nu există „aproape”: ori ai ghicit exact mesajul, ori hash-ul nu-ți spune nimic util.

### Când îl folosești / când NU

Avalanșa nu e ceva ce „folosești” direct; e o proprietate pe care o verifici când alegi o funcție hash. Toate funcțiile hash criptografice
serioase o au.

### Greșeli clasice

- Să crezi că, dacă două hash-uri „seamănă”, mesajele seamănă. Nu. Asemănarea hash-urilor nu spune nimic despre mesaje.
- Să folosești o funcție simplă, inventată de tine (de exemplu, suma literelor), pe post de hash. Fără avalanșă și fără rezistență la
  coliziuni, nu e un hash criptografic, e doar o sumă de control.

### Exemplu practic

- [../exemple/hash_si_avalanse.py](../exemple/hash_si_avalanse.py)

## Familia SHA: SHA-1, SHA-2, SHA-3

### Ce înseamnă numele

**SHA** vine de la **S**ecure **H**ash **A**lgorithm, „algoritm de hash securizat”. Numărul de după arată generația sau mărimea
rezultatului:

- **SHA-1** — generația 1, rezultat de 160 de biți.
- **SHA-2** — generația 2, o familie întreagă: SHA-224, SHA-256, SHA-384, SHA-512. Aici numărul e mărimea rezultatului în biți. **SHA-256**
  = Secure Hash Algorithm cu rezultat de **256 de biți**.
- **SHA-3** — generația 3, construcție internă complet diferită (bazată pe o funcție numită Keccak, pronunțat aproximativ „checiac”).
  Variante: SHA3-224, SHA3-256, SHA3-384, SHA3-512.

Familiile SHA au fost standardizate de **NIST** (**N**ational **I**nstitute of **S**tandards and **T**echnology, „Institutul Național de
Standarde și Tehnologie” din SUA).

Un **bit** e o unitate de informație cu două valori posibile, 0 sau 1. Un rezultat de 256 de biți scris în hexazecimal are 64 de caractere,
pentru că fiecare caracter hexazecimal reprezintă 4 biți: 256 / 4 = 64.

### Cum merge: SHA-256 în detaliu

Nu trebuie să memorezi pașii, dar e bine să știi ideea generală, pentru că multe funcții hash funcționează similar:

1. **Completarea (padding).** Mesajul e completat cu biți suplimentari până când lungimea lui ajunge la un multiplu de 512 biți. La final se
   scrie și lungimea originală a mesajului. *Padding* înseamnă în engleză „umplutură”.
2. **Împărțirea în blocuri.** Mesajul completat se taie în blocuri de câte 512 biți.
3. **Starea internă.** Funcția pornește cu 8 numere inițiale fixe, de câte 32 de biți (8 × 32 = 256). Valorile inițiale provin din
   rădăcinile pătrate ale primelor numere prime — o alegere publică, verificabilă, ca nimeni să nu suspecteze o „ușă secretă” în algoritm.
4. **Amestecarea fiecărui bloc.** Pentru fiecare bloc, funcția face 64 de runde de operații: adunări, rotații de biți, operații logice (ȘI,
   SAU, NU, SAU-exclusiv). Fiecare rundă amestecă starea internă cu o bucată din bloc.
5. **Rezultatul.** După ultimul bloc, cele 8 numere din stare formează hash-ul de 256 de biți.

Ideea-cheie: starea internă e ca o oală în care torni ingredientele pe rând și amesteci foarte bine după fiecare. La final, gustul (hash-ul)
depinde de tot ce ai pus, dar din gust nu poți afla rețeta exactă.

### SHA-1: pensionat

SHA-1 a fost standardul anilor 1990–2000. În 2017, cercetători de la Google au demonstrat practic o **coliziune** SHA-1: două fișiere PDF
diferite cu același hash SHA-1. Atacul, numit SHAttered, a costat mult calcul, dar a dovedit că SHA-1 nu mai e sigur.

Azi, browserele și sistemele serioase refuză SHA-1 pentru semnături și certificate. Nu-l mai folosi în nimic nou.

### SHA-3: generația nouă

SHA-3 nu e „SHA-2, dar mai bun” în sensul unei versiuni îmbunătățite pas cu pas. E o construcție diferită, aleasă printr-un concurs public
tocmai ca să existe o alternativă dacă SHA-2 ar fi spart vreodată. În prezent, SHA-2 (în special SHA-256) e sănătos și rămâne alegerea
implicită în majoritatea sistemelor.

### Când le folosești / când NU

- **SHA-256 / SHA-512:** alegerea implicită pentru integritate, semnături, amprente de fișiere. Sigure în prezent.
- **SHA3-256:** la fel de bun; util când vrei o construcție diferită sau când standardul proiectului îl cere.
- **SHA-1:** nu, în nimic nou. Doar dacă întreții un sistem vechi și nu ai alternativă.

### Greșeli clasice

- Să folosești SHA-256 direct pentru stocarea parolelor. E prea rapid — vezi secțiunea despre parole, mai jos.
- Să crezi că SHA-512 e „de două ori mai sigur” decât SHA-256 în orice situație. Ambele sunt, practic, imposibil de spart azi; alegerea
  depinde de context, nu de frică.

## MD5: spart de mult

### Ce înseamnă numele

**MD5** vine de la **M**essage **D**igest **5**, „rezumat de mesaj, versiunea 5”. A fost proiectat în 1991 de Ronald Rivest. Rezultatul are
128 de biți.

### Cum merge

Structura seamănă cu SHA-256: completare, blocuri de 512 biți, runde de amestecare, stare internă (aici de 128 de biți). Diferența e că MD5
e mai simplu și mai rapid — și, din păcate, spart.

Coliziunile MD5 au fost demonstrate din 2004, iar azi poți genera două fișiere diferite cu același MD5 în câteva secunde, pe un laptop
obișnuit. În 2008, cercetătorii au folosit coliziuni MD5 ca să falsifice un certificat digital — dovada că problema nu e doar teoretică.

### Când îl folosești / când NU

- **Nu** pentru securitate: nici parole, nici semnături, nici verificarea fișierelor descărcate de la necunoscuți.
- Acceptabil doar ca sumă de control fără miză de securitate, de exemplu ca să verifici că un fișier copiat între două discuri ale tale nu
  s-a corupt accidental. Și chiar și acolo, SHA-256 e la fel de ușor de folosit.

### Greșeli clasice

- „Site-ul oferă MD5-ul fișierului, deci e sigur.” Dacă atacatorul poate schimba fișierul, poate schimba și MD5-ul afișat. Iar dacă nu-l
  poate schimba, coliziunea MD5 tot îi permite să pregătească un fișier rău cu același MD5 ca fișierul bun.

## BLAKE2 și BLAKE3: rapide și moderne

### Ce înseamnă numele

**BLAKE** e numele unei familii de funcții hash numite după poetul și artistul englez William Blake. BLAKE2 e a doua generație, BLAKE3 a
treia. Nu e o prescurtare — e un nume propriu, ales de autori.

### Cum merge

BLAKE2 a fost proiectat să fie mai rapid decât SHA-256 pe procesoare obișnuite, păstrând siguranța. Are două variante principale: BLAKE2b
(rezultat până la 512 biți) și BLAKE2s (până la 256 de biți).

BLAKE3 e și mai rapid, pentru că poate procesa datele în paralel, pe mai multe nuclee ale procesorului deodată, și are o construcție internă
mai simplă. Rezultatul implicit e de 256 de biți, dar poate produce oricât de mult rezultat ai nevoie.

### Când le folosești / când NU

- **BLAKE2 / BLAKE3:** excelente pentru amprente de fișiere mari, sisteme de backup, verificări rapide. BLAKE3 e o alegere modernă foarte
  bună.
- **Nu** le folosi direct pentru parole — sunt rapide, iar pentru parole rapid = rău. (BLAKE2 stă însă la baza Argon2, funcția pentru parole
  de mai jos.)

### Greșeli clasice

- Să presupui că „mai nou” înseamnă automat „trebuie să migrez tot”. SHA-256 rămâne sigur; BLAKE3 câștigă mai ales la viteză.

## Coliziuni și paradoxul zilei de naștere

### Ce înseamnă numele

O **coliziune** (*collision*) înseamnă două mesaje diferite cu același hash.

**Paradoxul zilei de naștere** (*birthday paradox*) e un rezultat faimos din probabilități: într-o cameră cu doar 23 de oameni, șansa ca doi
dintre ei să aibă aceeași zi de naștere e mai mare de 50%. Sună imposibil — sunt 365 de zile posibile! — dar e adevărat.

### Cum merge

Secretul: nu comparăm fiecare om cu o zi anume, ci fiecare om cu fiecare alt om. Cu 23 de oameni există 253 de perechi, iar fiecare pereche
e o șansă de potrivire.

Același lucru se întâmplă la hash-uri. Dacă hash-ul are *n* biți, există 2^n valori posibile. Ai crede că trebuie să încerci cam 2^n mesaje
ca să găsești o coliziune. Greșit: datorită paradoxului, îți trebuie doar aproximativ **2^(n/2)** mesaje — rădăcina pătrată a numărului de
valori.

| Funcție | Biți | Coliziune după aprox. | Stare |
| --- | --- | --- | --- |
| MD5 | 128 | 2^64 mesaje (teoretic) | Spart mult mai ușor în practică |
| SHA-1 | 160 | 2^80 mesaje (teoretic) | Coliziune demonstrată în 2017 |
| SHA-256 | 256 | 2^128 mesaje | Infezabil practic |

2^128 e un număr atât de mare încât nu există destulă energie în Univers ca să faci calculul. De aceea SHA-256 e considerat sigur împotriva
coliziunilor.

Reține regula: **siguranța la coliziuni a unui hash de n biți e de n/2 biți.** De aceea vrem hash-uri lungi: 256 de biți ne dau 128 de biți
de siguranță reală la coliziuni.

### Când contează / când NU

Coliziunile contează când atacatorul poate pregăti ambele mesaje: de exemplu, un contract bun și unul rău cu același hash, semnează-l pe cel
bun și pretinde că ai semnat-l pe cel rău. Dacă atacatorul trebuie să potrivească hash-ul unui mesaj fix, dat de tine, e vorba de a doua
preimagine, care e mult mai greu de obținut.

### Greșeli clasice

- „Hash-ul meu are 128 de biți, deci atacatorul are nevoie de 2^128 încercări.” Nu pentru coliziuni: îi trebuie aproximativ 2^64, iar pentru
  MD5, din cauza defectelor de construcție, chiar mult mai puțin.

## Rainbow tables: tabele cu răspunsuri gata calculate

### Ce înseamnă numele

**Rainbow table** înseamnă „tabel curcubeu”. Numele vine de la tehnica de construcție, care folosește lanțuri de hash-uri marcate cu funcții
diferite, reprezentate de obicei în diagrame ca niște culori ale curcubeului.

### Cum merge

Analogie: în loc să rezolvi tema în seara dinaintea examenului, cumperi un caiet cu răspunsuri gata rezolvate pentru toate problemele
probabile.

Un atacator calculează dinainte hash-urile pentru milioane de parole probabile („123456”, „parola”, „mama123”...) și le stochează într-un
tabel uriaș. Când fură o bază de date cu hash-uri de parole, nu mai calculează nimic: caută hash-ul în tabel și află parola instantaneu.

Tabelele curcubeu sunt o variantă deșteaptă care economisește spațiu: în loc să stocheze fiecare parolă și hash-ul ei, stochează lanțuri
comprimate din care răspunsurile se pot reconstrui.

### Când contează / când NU

Contează enorm pentru parole stocate cu hash rapid și fără salt (vezi mai jos). Nu contează pentru verificarea integrității fișierelor:
acolo nu există „parole probabile” de precalculat.

### Greșeli clasice

- „Parola mea e un cuvânt obișnuit, dar hash-ul arată ca un șir aleatoriu, deci sunt în siguranță.” Nu: hash-ul unui cuvânt obișnuit e deja
  în tabelele atacatorului.

## Salt și pepper: condimente contra tabelelor

### Ce înseamnă numele

**Salt** înseamnă „sare” în engleză, **pepper** înseamnă „piper”. Sunt metafore culinare: adaugi un ingredient în plus înainte de
amestecare, ca rezultatul să fie diferit de fiecare dată.

### Cum merge

**Salt-ul** e o valoare aleatorie, diferită pentru fiecare utilizator, adăugată parolei înainte de hash:

```text
hash stocat = H(salt + parolă)
```

Salt-ul **nu e secret**. Se stochează lângă hash, în baza de date. Rolul lui nu e să ascundă, ci să facă fiecare hash unic:

- Doi utilizatori cu aceeași parolă vor avea hash-uri diferite, pentru că au salt-uri diferite.
- Tabelele curcubeu devin inutile: atacatorul ar trebui să construiască un tabel nou pentru fiecare salt în parte, ceea ce anulează tot
  avantajul precalculării.

**Pepper-ul** e un secret suplimentar, același pentru tot sistemul, păstrat separat de baza de date (de exemplu, într-un fișier de
configurare pe server sau într-un modul hardware). Dacă atacatorul fură doar baza de date, fără pepper nu poate testa parolele furate.

Diferența, pe scurt:

| | Salt | Pepper |
| --- | --- | --- |
| Unic per utilizator? | Da | Nu, același pentru toți |
| Secret? | Nu | Da |
| Unde se păstrează? | Lângă hash, în baza de date | Separat de baza de date |
| Contra ce apără? | Tabele precalculate, hash-uri identice | Furtul bazei de date |

### Când le folosești / când NU

- Salt: **întotdeauna**, la stocarea parolelor. Funcțiile moderne pentru parole (bcrypt, Argon2) generează salt-ul automat.
- Pepper: opțional, ca strat suplimentar, dacă poți păstra secretul separat și în siguranță. Dacă îl pierzi, nimeni nu se mai poate loga —
  deci atenție la copii de siguranță.

### Greșeli clasice

- Salt identic pentru toți utilizatorii sau salt = numele de utilizator. Atunci tabelele precalculate redevin posibile.
- Salt scurt sau previzibil. Folosește cel puțin 16 octeți aleatorii, generați de o sursă sigură de aleatoriu.
- A crede că salt-ul singur rezolvă problema parolelor. Nu: dacă hash-ul e rapid, atacatorul tot poate încerca miliarde de parole pe secundă
  pentru fiecare utilizator în parte. Salt-ul oprește precalcularea, dar nu încetinește atacul.

## HMAC: hash cu cheie secretă

### Ce înseamnă numele

**HMAC** vine de la **H**ash-based **M**essage **A**uthentication **C**ode: „cod de autentificare a mesajului, bazat pe hash”.
*Authentication* înseamnă „autentificare” — dovada că mesajul vine de la cine trebuie și n-a fost schimbat.

### Cum merge

Un hash simplu dovedește integritatea doar dacă atacatorul nu poate schimba și hash-ul. Dacă trimiți mesajul și hash-ul lui împreună,
atacatorul schimbă mesajul, recalculează hash-ul și destinatarul nu observă nimic.

HMAC adaugă o **cheie secretă**, cunoscută doar de expeditor și destinatar:

```text
HMAC(cheie, mesaj) = H( (cheie ⊕ opad) + H( (cheie ⊕ ipad) + mesaj ) )
```

Nu trebuie să memorezi formula. Ideea: cheia e amestecată în hash de două ori, într-un mod studiat și sigur. Rezultatul e un **sigiliu**:
cine nu are cheia nu poate produce un sigiliu valid pentru un mesaj modificat, chiar dacă știe funcția hash.

Analogie: sigiliul de ceară cu inelul personal. Oricine poate topi ceară, dar doar inelul tău lasă amprenta corectă.

De ce nu pur și simplu `H(cheie + mesaj)`? Pentru că unele funcții hash (inclusiv SHA-256) au o proprietate numită **extensie de lungime**
(*length extension*): cunoscând `H(cheie + mesaj)`, atacatorul poate calcula `H(cheie + mesaj + adaos)` fără să știe cheia. Construcția HMAC
a fost proiectată tocmai ca să blocheze acest atac.

### Când îl folosești / când NU

- Folosește HMAC când două părți care împart o cheie secretă trebuie să verifice integritatea și autenticitatea mesajelor: cereri către un
  API (**API** = **A**pplication **P**rogramming **I**nterface, „interfață de programare a aplicațiilor” — modul în care programele vorbesc
  între ele), cookie-uri semnate, token-uri.
- Nu folosi HMAC ca să ascunzi mesajul: HMAC nu criptează nimic. Mesajul rămâne citibil; sigiliul doar îl protejează de modificări.
- Nu folosi HMAC pentru parole: pentru parole există funcții lente dedicate, mai jos.

### Greșeli clasice

- `H(cheie + mesaj)` inventat acasă, în loc de HMAC.
- Compararea sigiliilor cu `==` obișnuit, care se oprește la prima diferență și scurge informație prin timp de răspuns. Folosește comparația
  în timp constant din biblioteca standard (în Python: `hmac.compare_digest`).

### Exemplu practic

- [../exemple/hmac_demo.py](../exemple/hmac_demo.py)

## Parole: de ce hash-ul rapid e rău

### Problema

SHA-256 e proiectat să fie **rapid**: un calculator obișnuit calculează milioane de hash-uri pe secundă, iar o placă video modernă,
miliarde. Pentru verificarea fișierelor, viteza e un avantaj.

Pentru parole, viteza e un dezastru. Parolele oamenilor sunt scurte și previzibile. Dacă atacatorul fură baza de date cu hash-uri SHA-256
(chiar și cu salt), poate încerca miliarde de parole candidate pe secundă, până o găsește pe cea corectă. Salt-ul îl obligă să atace fiecare
utilizator separat, dar la miliarde de încercări pe secundă, asta nu-l încetinește destul.

Analogie: lacătul de la ușă care se deschide după 3 încercări greșite e sigur. Un lacăt care te lasă să încerci un miliard de chei pe
secundă nu e sigur, oricât de bun ar fi mecanismul.

Soluția: funcții hash **intenționat lente** și **costisitoare ca memorie**, proiectate special pentru parole. Le numim **KDF** — **K**ey
**D**erivation **F**unction, „funcție de derivare a cheii”: o funcție care transformă o parolă într-o cheie sau într-o valoare stocabilă, cu
cost reglabil.

Ideea: verificarea unei parole la logare durează, să zicem, 0,3 secunde. Utilizatorul nu observă. Dar atacatorul, care trebuie să încerce
miliarde de parole, ar avea nevoie de miliarde × 0,3 secunde — ani întregi. Iar dacă funcția cere și multă memorie (zeci sau sute de
megaocteți per încercare), atacatorul nu poate rula multe încercări în paralel pe placa video, pentru că nu-i ajunge memoria.

### bcrypt

**Ce înseamnă numele:** **bcrypt** vine de la **B**lowfish (cifrul pe care e bazat) + **crypt** (prescurtare de la
*cryptography*, „criptografie”, și numele vechii funcții Unix de hash pentru parole).

**Cum merge:** bcrypt aplică o operație costisitoare de un număr reglabil de ori. Parametrul se numește **cost** sau **factor de lucru**
(*work factor*): cost 12 înseamnă 2^12 = 4096 de repetări. Fiecare creștere cu 1 dublează timpul. Salt-ul e generat și stocat automat, în
același șir cu hash-ul.

**Limite:** bcrypt acceptă parole de cel mult 72 de octeți (restul e ignorat tăcut în multe implementări) și folosește puțină memorie, deci
plăcile video îl pot ataca relativ eficient. Rămâne totuși o alegere acceptabilă și foarte răspândită.

### scrypt

**Ce înseamnă numele:** **scrypt** se pronunță „es-cript”. Numele lipește litera **s** de **crypt** (de la *cryptography*,
„criptografie”, și vechea funcție Unix pentru parole); autorul nu a dat o explicație oficială pentru „s”, așa că nu inventăm una. A fost
creat în 2009 de Colin Percival.

**Cum merge:** scrypt a fost primul KDF popular proiectat să consume **multă memorie**, nu doar timp. Parametrii controlează câtă memorie și
cât calcul se folosesc. Asta lovește exact în avantajul plăcilor video și al circuitelor specializate: memoria e scumpă și nu se poate
paraleliza la nesfârșit.

**Limite:** parametrii sunt mai greu de reglat corect decât la bcrypt sau Argon2. Rămâne o opțiune bună, mai ales unde e deja implementat
corect.

### Argon2: recomandarea modernă

**Ce înseamnă numele:** **Argon2** e numit după **argon**, gazul nobil din tabelul periodic, plus cifra 2 pentru că e a doua versiune a
proiectului. A câștigat în 2015 concursul internațional **Password Hashing Competition** („competiția de hash pentru parole”), organizat
tocmai ca să aleagă un standard modern.

**Cum merge:** Argon2 e reglabil pe trei dimensiuni: timp (număr de treceri), memorie (câți megaocteți folosește) și paralelism (câte fire
de execuție). Intern folosește BLAKE2 ca piesă de amestecare. Salt-ul e generat automat.

Are trei variante, numite cu litere mici:

| Variantă | Nume complet | La ce e bună |
| --- | --- | --- |
| **Argon2d** | d = *data-dependent*, „dependent de date” | Accesul la memorie depinde de parolă; rezistă bine la atacuri cu hardware specializat, dar poate scurge informație prin timp. Potrivit pentru criptomonede și contexte fără atacator care măsoară timpul. |
| **Argon2i** | i = *data-independent*, „independent de date” | Accesul la memorie nu depinde de parolă; rezistă la atacuri prin măsurarea timpului, dar e ceva mai slab contra hardware-ului specializat. |
| **Argon2id** | id = combinația celor două | Prima jumătate ca Argon2i, a doua ca Argon2d. **Alegerea recomandată** pentru stocarea parolelor. |

Regula simplă: pentru parole, folosește **Argon2id**, cu parametrii recomandați de biblioteca ta sau de ghidurile **OWASP** (**O**pen
**W**orldwide **A**pplication **S**ecurity **P**roject, o organizație nonprofit care publică ghiduri de securitate pentru aplicații web).

### PBKDF2: veteranul

**Ce înseamnă numele:** **PBKDF2** vine de la **P**assword-**B**ased **K**ey **D**erivation **F**unction **2**: „funcție de derivare a cheii
bazată pe parolă, versiunea 2”.

**Cum merge:** PBKDF2 aplică HMAC de foarte multe ori, în lanț: rezultatul unei aplicări devine intrarea următoarei. Numărul de repetări se
numește **iterații** (*iterations*). Cu cât mai multe iterații, cu atât mai lent — pentru tine și pentru atacator.

**Limite:** PBKDF2 consumă timp, dar aproape deloc memorie, deci plăcile video îl atacă eficient. Standardele actuale cer sute de mii de
iterații (de exemplu, peste 600.000 pentru PBKDF2 cu HMAC-SHA-256, conform OWASP). Rămâne acceptabil unde e cerut de standarde sau de
compatibilitate (de exemplu, în unele sisteme de criptare a discurilor), dar pentru un proiect nou, Argon2id e mai bun.

### Tabel comparativ: funcții pentru parole

| Funcție | Lentă intenționat? | Multă memorie? | Recomandare |
| --- | --- | --- | --- |
| SHA-256 / MD5 | Nu | Nu | Niciodată pentru parole |
| PBKDF2 | Da (iterații) | Nu | Acceptabil, cu multe iterații |
| bcrypt | Da (cost) | Puțină | Bun, foarte răspândit |
| scrypt | Da | Da | Bun, parametri mai greu de reglat |
| Argon2id | Da | Da | Prima alegere azi |

### Când le folosești / când NU

- Stochezi parole într-un proiect nou: **Argon2id**.
- Bibliotecă sau sistem care oferă doar bcrypt: bcrypt cu cost cel puțin 12 e o alegere respectabilă.
- Trebuie să respecți un standard care cere PBKDF2: PBKDF2 cu numărul de iterații recomandat azi, nu cel de acum 15 ani.
- Niciodată: MD5, SHA-1, SHA-256 simplu, cu sau fără salt.

### Greșeli clasice

- „Am adăugat salt la SHA-256, deci parolele sunt sigure.” Salt-ul oprește tabelele precalculate, dar atacul prin încercări masive rămâne
  rapid. Îți trebuie și lentoare.
- Parametri prea mici, aleși „ca să nu se plângă utilizatorii”. 0,3–1 secundă la logare e imperceptibil pentru om și devastator pentru
  atacator.
- A inventa propria schemă de hash pentru parole. Folosește o bibliotecă matură, care generează salt-ul și stochează parametrii împreună cu
  hash-ul.
- A stoca parola criptată (reversibil) în loc de hash. Parolele nu trebuie recuperate niciodată, doar verificate. Dacă utilizatorul își uită
  parola, i-o resetezi, nu i-o spui înapoi.

### Exemplu practic

- [../exemple/parole_pbkdf2.py](../exemple/parole_pbkdf2.py)

## Rezumatul capitolului

- Hash = amprentă de lungime fixă, ireversibilă, cu efect de avalanșă.
- SHA-256 e alegerea implicită pentru integritate; MD5 și SHA-1 sunt sparte; BLAKE2/BLAKE3 sunt alternative moderne și rapide.
- Coliziunile apar după aproximativ rădăcina pătrată a numărului de hash-uri posibile — paradoxul zilei de naștere.
- Salt-ul unic per utilizator învinge tabelele curcubeu; pepper-ul adaugă un secret separat.
- HMAC = hash cu cheie secretă, pentru integritate și autentificare.
- Pentru parole: funcții lente și flămânde de memorie — Argon2id prima alegere, apoi bcrypt și scrypt; PBKDF2 cu multe iterații, dacă e
  cerut.

## Exercițiu scurt

Fără soluție aici (soluțiile sunt într-un fișier separat):

1. Calculează SHA-256 pentru `parola123` și pentru `parola124`. Câte caractere hexazecimale se potrivesc, din întâmplare, între cele două
   hash-uri? Ce proprietate ai observat?
2. Un site stochează parolele ca SHA-256 cu salt unic per utilizator. Atacatorul fură baza de date. Ce atacuri mai poate face și ce atacuri
   nu mai poate face? Ce ai schimba tu în proiectare?
3. De ce un hash de 256 de biți oferă doar aproximativ 128 de biți de siguranță împotriva coliziunilor? Explică în două-trei propoziții,
   folosind o analogie cu zilele de naștere.
