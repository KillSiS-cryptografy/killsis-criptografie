# Capitolul 00 — Introducere: ce este criptografia?

## Analogie simplă: cutia cu lacăt

Imaginează-ți că vrei să-i trimiți unui prieten un bilet secret, dar curierul care duce biletul e curios și
citește tot ce prinde.

Dacă pui biletul într-o cutie transparentă, curierul îl citește. Dacă pui biletul într-o cutie opacă, dar fără
lacăt, curierul o deschide, citește, o închide la loc și tu nu afli niciodată.

Așa că pui biletul într-o cutie de metal și o încui cu un lacăt. Prietenul tău are o copie a cheii, deci poate
deschide cutia. Curierul vede doar o cutie încuiată. Poate s-o zgâlțâie, poate s-o cântărească, dar nu poate
citi biletul.

Asta e, în esență, criptografia: transformi un mesaj citibil în ceva de necitit pentru oricine nu are cheia
potrivită.

Dar mai e ceva. Imaginează-ți că prietenul tău primește cutia și lacătul pare intact, dar cineva a deschis-o
pe drum, a schimbat biletul cu altul și a încuiat-o la loc cu o cheie falsă. Prietenul tău citește un mesaj
fals și crede că e de la tine.

De asta criptografia modernă nu înseamnă doar „ascunde mesajul”. Înseamnă și „dovedește că mesajul n-a fost
schimbat” și „dovedește că mesajul chiar vine de la cine trebuie”.

Pe parcursul capitolelor o să revenim mereu la trei idei:

1. **Cutia** — mesajul ascuns.
2. **Cheia** — secretul care deschide cutia.
3. **Sigiliul** — dovada că nimeni n-a umblat în cutie.

## Cum funcționează de fapt

Cuvântul **criptografie** vine din greacă: *kryptós* înseamnă „ascuns”, iar *gráphein* înseamnă „a scrie”.
Deci, literal, „scriere ascunsă”.

În practică, criptografia e o ramură a matematicii aplicate care se ocupă cu protejarea informației. Nu e
magie și nu e „cod secret inventat de spioni”. E matematică verificată de mii de oameni, testată ani de zile,
iar siguranța ei nu se bazează pe faptul că nimeni nu știe cum funcționează — o să vedem imediat de ce.

### Vocabularul de bază

Aproape toți termenii din domeniu sunt în engleză, așa că îi explicăm pe fiecare la prima apariție. Nu trebuie
să-i memorezi dintr-o dată; revino aici când uiți unul.

| Termen | Ce înseamnă literal | Ce înseamnă de fapt |
| --- | --- | --- |
| **plaintext** | „text clar” (*plain* = simplu, clar; *text* = text) | Mesajul original, citibil. Biletul din cutie. |
| **ciphertext** | „text cifrat” (*cipher* = cifru, metodă de ascundere) | Mesajul transformat, de necitit fără cheie. Cutia încuiată. |
| **key** | „cheie” | Secretul care permite criptarea și/sau decriptarea. |
| **encryption** | „criptare” | Transformarea plaintext → ciphertext. |
| **decryption** | „decriptare” | Transformarea ciphertext → plaintext. |
| **algorithm** | „algoritm” | Rețeta matematică, pașii exacți ai transformării. |
| **cipher** | „cifru” | Un algoritm concret de criptare, de exemplu AES. |

Observă ceva important: **algoritmul** și **cheia** sunt două lucruri diferite.

- Algoritmul e rețeta: „amestecă, rotește, adună, repetă”.
- Cheia e ingredientul secret: un număr foarte mare, ales aleatoriu, pe care îl știu doar cei care au voie.

Analogie: lacătul de pe cutie e construit după un plan pe care îl știe toată lumea — orice lăcătuș poate
desena planul. Dar cheia ta are dinții tăiați într-un fel anume, și doar copia aceea deschide lacătul tău.

### Un exemplu mic, de jucărie

Cel mai vechi cifru cunoscut e **cifrul lui Cezar**, folosit acum vreo 2000 de ani. Regula: fiecare literă se
mută cu un număr fix de poziții în alfabet.

```text
Plaintext:   SALUT
Cheie:       mută fiecare literă cu 3 poziții
Ciphertext:  VDOXW  (S→V, A→D, L→O, U→X, T→W)
```

Cheia aici e numărul 3. Dacă știi cheia, muți înapoi cu 3 și recuperezi mesajul.

Cifrul lui Cezar e o jucărie: are doar 25 de chei posibile, deci un atacator le încearcă pe toate în câteva
secunde. Criptografia modernă folosește chei cu atât de multe posibilități încât încercarea tuturor ar dura
mai mult decât vârsta Universului, chiar și cu toate calculatoarele din lume.

De exemplu, o cheie de **128 de biți** înseamnă un număr ales dintre 2^128 posibilități. Un **bit** (din
engleză *binary digit*, „cifră binară”) e cea mai mică unitate de informație: poate fi 0 sau 1. Deci 128 de
biți înseamnă 128 de alegeri între 0 și 1, adică aproximativ 340 de miliarde de miliarde de miliarde de
miliarde de combinații. Nu le poți încerca pe toate. Punct.

## Principiul lui Kerckhoffs

### Ce înseamnă numele

**Auguste Kerckhoffs** a fost un criptograf olandez din secolul al XIX-lea. În 1883 a formulat șase principii
pentru cifrurile militare. Al doilea dintre ele a rămas celebru și poartă azi numele lui.

### Cum merge

Principiul lui Kerckhoffs spune, pe scurt:

> Siguranța unui sistem de criptare trebuie să depindă doar
> de secretul cheii, nu de secretul algoritmului.

Cu alte cuvinte: presupune că atacatorul știe exact cum funcționează algoritmul tău. Îi știe fiecare pas,
fiecare formulă. Singurul lucru pe care nu-l știe e cheia. Dacă, în condițiile astea, mesajul tot nu poate fi
citit, atunci sistemul e bun.

Analogie: lacătul de pe ușa casei tale e vândut în magazine. Oricine poate cumpăra unul identic, îl poate
desface, îl poate studia bucată cu bucată. Siguranța casei tale nu vine din faptul că hoțul nu știe cum arată
un lacăt din interior. Vine din faptul că nu are cheia ta.

### Când îl folosești / când NU

Îl folosești mereu, ca regulă de gândire:

- Dacă un produs spune „algoritmul nostru e secret, de asta e sigur”, fugi. E un semn clasic de produs prost.
- Algoritmii buni sunt publici, studiați de universități și de cercetători independenți ani de zile. Faptul că
  nimeni n-a reușit să-i spargă, deși toată lumea a încercat, e dovada că sunt buni.

Excepția aparentă: în armată și în servicii secrete se mai folosește și secretul algoritmului ca strat
suplimentar. Dar nici acolo siguranța nu se bazează *doar* pe asta. E un bonus, nu fundația.

### Greșeli clasice

- **„Am inventat propriul meu algoritm de criptare, e sigur pentru că nimeni nu-l știe.”** Nu. E aproape sigur
  spart ușor, doar că nimeni n-a încercat încă. Criptografia e un domeniu în care aproape fiecare idee
  „genială” a fost deja încercată și spartă de altcineva.
- **A ascunde cheia în cod.** Dacă cheia e scrisă în program, oricine are programul are și cheia. E ca și cum
  ai lipi cheia de cutie, cu bandă adezivă, și ai spera că curierul nu se uită.

## Cele trei scopuri: CIA

### Ce înseamnă numele

**CIA** vine de la trei cuvinte englezești:

- **C**onfidentiality — confidențialitate
- **I**ntegrity — integritate
- **A**vailability — disponibilitate

Nu are legătură cu agenția americană de spionaj cu același nume prescurtat. E doar o coincidență de litere,
dar una ușor de reținut.

### Cum merge

Cele trei scopuri răspund la trei întrebări diferite:

1. **Confidențialitate:** „Poate altcineva citi mesajul?” Răspunsul dorit: nu. Asta face criptarea clasică —
   cutia încuiată.

2. **Integritate:** „A fost mesajul schimbat pe drum?” Răspunsul dorit: dacă a fost schimbat, vreau să aflu.
   Asta face sigiliul — în capitolele următoare o să-l numim **MAC** (*Message Authentication Code*, „cod de
   autentificare a mesajului”) sau semnătură digitală.

3. **Disponibilitate:** „Pot ajunge la mesajul meu când am nevoie de el?” Dacă îți criptezi fișierele și
   pierzi cheia, confidențialitatea e perfectă — nici tu nu le mai poți citi. Asta e o problemă de
   disponibilitate.

Analogie cu un seif: confidențialitatea înseamnă că hoțul nu vede ce e înăuntru. Integritatea înseamnă că,
dacă cineva a umblat în seif, se vede. Disponibilitatea înseamnă că tu poți deschide seiful când ai nevoie, nu
că ai pierdut combinația pentru totdeauna.

### Când îl folosești / când NU

Folosește CIA ca listă de verificare când proiectezi ceva: „Am acoperit toate trei?” Multe sisteme acoperă
doar primul punct și uită de integritate — și atunci atacatorul nu citește mesajul, ci îl modifică, ceea ce
poate fi mai rău.

### Greșeli clasice

- Să crezi că criptarea singură garantează integritatea. Nu o face. Un mesaj criptat poate fi modificat fără
  ca destinatarul să-și dea seama, dacă nu există un sigiliu.
- Să uiți de disponibilitate: chei pierdute, copii de siguranță necriptate sau, invers, copii de siguranță
  criptate cu o cheie pe care n-o mai are nimeni.

## Encoding vs. encryption vs. hashing

Astea trei sunt confundate constant, inclusiv de oameni care lucrează în IT. Sunt trei lucruri complet
diferite.

### Encoding (codificare)

**Encoding** înseamnă „codificare” — rescrierea informației într-un alt format, fără niciun secret.

Analogie: scrii un mesaj cu litere mari în loc de litere mici. Sau îl scrii în alfabetul Morse. Oricine știe
regula poate citi mesajul. Nu există cheie, nu există secret.

Scopul codificării nu e ascunderea, ci **transportul**: unele sisteme acceptă doar anumite caractere, așa că
transformi datele într-o formă pe care sistemul o acceptă.

Exemple: **Base64** și **Hex**, explicate mai jos.

### Encryption (criptare)

**Encryption** înseamnă „criptare” — transformarea mesajului cu o cheie secretă, astfel încât doar cine are
cheia să-l poată transforma înapoi.

Analogie: cutia cu lacăt. Transformarea e **reversibilă**, dar numai cu cheia.

### Hashing (rezumare cu amprentă)

**Hashing** vine de la englezescul *hash*, care înseamnă „tocat mărunt, amestecat”. Un **hash** e o amprentă a
datelor: o valoare scurtă, de lungime fixă, calculată din date.

Analogie: amprenta digitală a unui om. Amprenta te ajută să recunoști omul, dar din amprentă nu poți
reconstrui omul întreg. La fel, din hash nu poți reconstrui mesajul original.

Transformarea e **ireversibilă** intenționat. Hash-ul se folosește ca să verifici dacă datele s-au schimbat și
ca să stochezi parole fără să le stochezi de fapt. Capitolul 01 e dedicat în întregime hash-urilor.

### Tabel comparativ

| | Encoding | Encryption | Hashing |
| --- | --- | --- | --- |
| Scop | Transport, format | Ascundere | Amprentă, verificare |
| Are cheie? | Nu | Da | Nu (de obicei) |
| Reversibil? | Da, de oricine | Da, doar cu cheia | Nu |
| Lungime rezultat | Crește puțin | Aproximativ la fel | Fixă, mereu |
| Exemple | Base64, Hex | AES, ChaCha20 | SHA-256, Argon2 |

Dacă reții un singur lucru din capitolul ăsta, reține tabelul de mai sus.

## Base64 și Hex: codificare, nu criptare

### Ce înseamnă numele

**Base64** înseamnă „baza 64”: datele sunt rescrise folosind un alfabet de 64 de caractere — literele mari,
literele mici, cifrele și încă două semne (`+` și `/`, de obicei). Numele vine din matematică: sistemul nostru
obișnuit de numărare e în „baza 10” pentru că folosește 10 cifre (0–9). Base64 folosește 64 de „cifre”.

**Hex** e prescurtarea de la *hexadecimal*, „hexazecimal”: un sistem de numărare în baza 16, cu cifrele 0–9 și
literele A–F. *Hexa* înseamnă „șase” în greacă, *decem* înseamnă „zece” în latină: 6 + 10 = 16.

### Cum merge

Calculatorul stochează totul ca biți (0 și 1). Uneori vrei să trimiți date binare — o poză, un fișier, o cheie
— printr-un canal care acceptă doar text, de exemplu într-un e-mail sau într-un fișier de configurare.

- **Hex:** fiecare grup de 4 biți devine un caracter 0–9 sau A–F. Un octet (8 biți, în engleză *byte*) devine
  două caractere. De exemplu, litera `A` devine `41`.
- **Base64:** fiecare grup de 6 biți devine un caracter din alfabetul de 64. Rezultatul e mai scurt decât Hex,
  dar folosește mai multe tipuri de caractere.

Ambele transformări sunt publice, fără cheie, și oricine le poate inversa instantaneu. Un text în Base64 arată
„criptat” pentru un ochi neantrenat — șir lung de litere și cifre, uneori terminat cu `=` — dar nu ascunde
absolut nimic.

```text
Plaintext:  salut
Base64:     c2FsdXQ=
Hex:        73616c7574
```

Oricine lipește `c2FsdXQ=` într-un decodor Base64 obține `salut`. Fără parolă, fără cheie, fără efort.

### Când le folosești / când NU

Folosește-le când trebuie să reprezinți date binare ca text: chei afișate utilizatorului, amprente hash
afișate pe ecran, imagini incluse într-un fișier text.

Nu le folosi niciodată ca să „ascunzi” ceva: parole, token-uri (un **token** e un șir secret folosit ca dovadă
de acces, ca un bilet de intrare), date personale. Dacă vezi într-un program o parolă „protejată” cu Base64,
parola e, practic, scrisă în clar.

### Greșeli clasice

- „Am criptat parola cu Base64.” Nu ai criptat nimic.
- Să confunzi lungimea cu siguranța: un șir Base64 lung nu e mai sigur decât unul scurt. Ambele se decodează
  la fel de ușor.
- Să crezi că, dacă adaugi mai multe straturi (Base64 peste Base64 peste Hex), devine sigur. Zece cutii
  transparente, una în alta, tot transparente sunt.

### Exemplu practic

Rulează exemplul și vezi cu ochii tăi cum Base64 și Hex se decodează fără nicio cheie:

- [../exemple/base64_nu_e_criptare.py](../exemple/base64_nu_e_criptare.py)

## Ce urmează

Acum ai vocabularul și harta generală:

- **Encoding** — rescriere fără secret (Base64, Hex).
- **Hashing** — amprentă ireversibilă (capitolul 01).
- **Encryption simetrică** — aceeași cheie încuie și descuie (capitolul 02).
- Mai târziu: criptare asimetrică, unde cheia de încuiat e diferită de cheia de descuiat.

## Exercițiu scurt

Fără să cauți soluția (soluțiile sunt într-un fișier separat):

1. Un coleg îți spune: „Am securizat baza de date: parolele sunt stocate în Base64, de două ori, ca să fie
   extra sigur.” Explică-i, în trei propoziții, de ce greșește și ce ar trebui să folosească în loc pentru
   parole.
2. Pentru fiecare situație, spune dacă ai nevoie de confidențialitate, integritate sau disponibilitate (pot fi
   mai multe): (a) trimiți o poză privată unui prieten; (b) descarci un program de pe internet și vrei să știi
   că nu a fost modificat; (c) îți faci copie de siguranță la fotografii.
3. Decodează manual, cu un decodor Base64, șirul `Y3JpcHRvZ3JhZmll`. Ce ai obținut și ce dovedește asta despre
   Base64?
