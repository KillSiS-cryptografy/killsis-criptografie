# Capitolul 02 — Criptare simetrică: aceeași cheie încuie și descuie

## Analogie simplă: o singură cheie pentru lacăt

În capitolul 00 am pus biletul într-o cutie cu lacăt, iar prietenul avea o copie a cheii. Asta e criptarea **simetrică**: aceeași cheie
încuie și descuie.

„Simetric” înseamnă că cele două părți fac același lucru, în oglindă: tu încui cu cheia, prietenul descuie cu aceeași cheie. Nu există o
cheie „de încuiat” și alta „de descuiat” — asta va fi criptarea asimetrică, într-un capitol următor.

Analogie cu vopseaua magică, pentru varianta modernă: imaginează-ți un amestec de culori care, amestecat cu mesajul, îl face de necitit.
Cine are aceeași rețetă secretă de vopsea poate separa culorile și recupera mesajul. Cine nu o are vede doar o mâzgăleală.

Punctul slab al criptării simetrice e evident din analogie: **cum îi dai prietenului copia cheii fără ca curierul s-o copieze pe drum?**
Problema asta se numește **distribuirea cheii** (*key distribution*) și e motivul pentru care există criptarea asimetrică. Dar odată ce
amândoi aveți cheia, criptarea simetrică e rapidă și sigură — de aceea tot internetul o folosește pentru datele propriu-zise.

## Cum funcționează de fapt

Criptarea simetrică primește trei lucruri la intrare:

1. **Plaintext-ul** — mesajul clar.
2. **Cheia** — secretul, de obicei 128 sau 256 de biți aleatorii.
3. Adesea, o valoare publică unică numită **IV** sau **nonce** (explicate mai jos), care face ca același mesaj criptat de două ori să arate
   diferit.

Și produce **ciphertext-ul**: date care, fără cheie, arată ca zgomot aleatoriu.

Există două familii mari:

- **Cifruri pe blocuri** (*block ciphers*): taie mesajul în bucăți fixe (blocuri) și criptează fiecare bucată. Exemplul principal: AES.
- **Cifruri în flux** (*stream ciphers*): generează un flux de biți pseudoaleatorii și îl combină cu mesajul bit cu bit. Exemplul principal:
  ChaCha20.

Le luăm pe rând.

## Block cipher vs. stream cipher

### Ce înseamnă numele

- **Block cipher** = „cifru pe blocuri” (*block* = bloc, bucată). Lucrează pe bucăți de mărime fixă, de obicei 128 de biți (16 octeți).
- **Stream cipher** = „cifru în flux” (*stream* = flux, curent, ca un râu). Lucrează continuu, octet cu octet sau bit cu bit.

### Cum merge

**Block cipher:** mesajul e tăiat în blocuri de câte 16 octeți. Fiecare bloc trece printr-o mașinărie matematică (aceeași pentru toate
blocurile, dar combinată diferit — vezi modurile de operare) și iese un bloc criptat, tot de 16 octeți. Dacă mesajul nu se împarte exact în
blocuri, ultimul bloc se completează cu **padding** („umplutură”).

Analogie: o mașină de tocat care primește câte o bucată de mărime fixă și scoate o bucată amestecată de aceeași mărime.

**Stream cipher:** cheia și nonce-ul alimentează un generator care produce un flux nesfârșit de octeți pseudoaleatorii, numit **keystream**
(„flux de cheie”: *key* = cheie, *stream* = flux). Ciphertext-ul se obține combinând fiecare octet al mesajului cu octetul corespunzător din
keystream, prin operația **XOR** (**exclusive or**, „sau exclusiv”: rezultatul e 1 dacă biții diferă, 0 dacă sunt la fel).

```text
ciphertext[i] = plaintext[i] XOR keystream[i]
plaintext[i]  = ciphertext[i] XOR keystream[i]   (XOR de două ori anulează)
```

Analogie: vopseaua magică. Keystream-ul e vopseaua; amestecată cu mesajul, îl ascunde. Amestecată din nou, exact la fel, îl revelează —
pentru că XOR aplicat de două ori cu aceeași valoare readuce originalul.

### Când le folosești / când NU

În practică nu alegi „block sau stream” în abstract; alegi o construcție completă, testată: de obicei **AES-GCM** sau **ChaCha20-Poly1305**
(ambele explicate mai jos). Ambele îți dau criptare + sigiliu de integritate, ceea ce un cifru gol nu îți dă.

### Greșeli clasice

- A folosi un cifru „gol”, fără autentificare, și a crede că mesajul e protejat complet. Fără sigiliu, atacatorul poate modifica
  ciphertext-ul fără să fie detectat.
- A reutiliza același keystream pentru două mesaje. La stream ciphers, asta e catastrofal — vezi secțiunea despre nonce.

## AES: standardul mondial

### Ce înseamnă numele

**AES** vine de la **A**dvanced **E**ncryption **S**tandard: „standardul avansat de criptare”. A fost ales în 2001, după un concurs public
organizat de NIST (**N**ational **I**nstitute of **S**tandards and **T**echnology, institutul american de standarde), ca înlocuitor pentru
vechiul DES.

Algoritmul câștigător se numea **Rijndael**, după numele celor doi criptografi belgieni care l-au proiectat: Vincent **Rij**men și Joan
**Dae**lmen — numele e o combinație a numelor lor de familie. Deci AES și Rijndael sunt, practic, același lucru: Rijndael e numele
algoritmului, AES e numele standardului.

### Cum merge

AES e un block cipher cu blocuri de **128 de biți** (16 octeți), indiferent de mărimea cheii. Cheia poate avea trei mărimi:

| Variantă | Cheie | Runde de amestecare |
| --- | --- | --- |
| AES-128 | 128 biți | 10 |
| AES-192 | 192 biți | 12 |
| AES-256 | 256 biți | 14 |

O **rundă** e o trecere completă prin mașinăria de amestecare. În fiecare rundă, blocul — privit ca un tabel de 4×4 octeți — trece prin
patru operații:

1. **SubBytes** („înlocuiește octeții”): fiecare octet e înlocuit cu altul, după un tabel fix, public.
2. **ShiftRows** („mută rândurile”): rândurile tabelului sunt rotite cu poziții diferite.
3. **MixColumns** („amestecă coloanele”): coloanele sunt amestecate matematic între ele.
4. **AddRoundKey** („adaugă cheia rundei”): blocul e combinat prin XOR cu o bucată derivată din cheie.

După 10–14 runde, fiecare bit al rezultatului depinde de fiecare bit al mesajului și al cheii. Fără cheie, inversarea e practic imposibilă.

Analogie: un cub Rubik amestecat după o rețetă secretă, de multe ori, cu mișcări care depind de cheie. Oricine vede cubul amestecat, dar
doar cine știe rețeta îl poate readuce la starea inițială — și rețeta are mai multe posibilități decât atomi în Univers.

### AES-128 sau AES-256?

Ambele sunt sigure azi împotriva atacurilor cunoscute. AES-128 are 2^128 chei posibile — imposibil de încercat toate. AES-256 oferă o marjă
suplimentară, de exemplu împotriva viitoarelor calculatoare cuantice (care, teoretic, ar înjumătăți siguranța efectivă a cheii: AES-256 ar
rămâne la ~128 de biți de siguranță, AES-128 ar scădea la ~64). Costul: AES-256 e puțin mai lent.

Regulă practică: AES-128 e suficient; AES-256 e alegerea prudentă dacă performanța nu e critică. Nu alege între ele din frică, ci din
context.

### Când îl folosești / când NU

- Folosește AES întotdeauna printr-un **mod de operare** autentificat, de preferință **GCM** (mai jos). AES singur, bloc cu bloc, nu e un
  sistem complet.
- Nu implementa AES de la zero într-un proiect real. Folosește biblioteca standard a limbajului sau o bibliotecă matură: implementările
  moderne folosesc instrucțiuni hardware dedicate și sunt protejate contra atacurilor prin măsurarea timpului.

### Greșeli clasice

- „Folosim criptare AES-256” spus ca argument complet de securitate, fără a menționa modul de operare, gestionarea cheilor sau
  autentificarea. AES-256 în modul ECB (mai jos) poate fi o sită; AES-128 în modul GCM, cu chei bine gestionate, e excelent.
- Cheie derivată direct dintr-o parolă scurtă, fără KDF (**K**ey **D**erivation **F**unction, funcție de derivare a cheii — vezi capitolul
  01). O parolă de 8 caractere nu devine sigură doar pentru că e „întinsă” la 256 de biți.

## Moduri de operare: ECB, CBC, CTR, GCM

Un block cipher criptează un singur bloc. Mesajele reale sunt mai lungi de 16 octeți, deci ai nevoie de o rețetă care să lege blocurile
între ele. Rețeta se numește **mod de operare** (*mode of operation*).

Analogie: ai o mașină care încuiere o singură cutie mică. Modul de operare e planul pentru cum încui un șir întreg de cutii: fiecare
separat? legate cu lanțuri între ele? cu un sigiliu la final?

### ECB: modul care arată pinguinul

**Ce înseamnă numele:** **ECB** vine de la **E**lectronic **C**ode**b**ook: „carte de coduri electronică”. O *codebook* e un dicționar în
care fiecare cuvânt are un cod corespunzător.

**Cum merge:** fiecare bloc e criptat independent, cu aceeași cheie. Același bloc de plaintext dă întotdeauna același bloc de ciphertext —
exact ca într-un dicționar: același cuvânt, același cod.

**De ce e rău:** tiparele din mesaj rămân vizibile. Exemplul celebru e imaginea unui pinguin criptată în ECB: conturul pinguinului se vede
perfect, pentru că zonele uniforme ale imaginii (fundalul alb, corpul negru) produc blocuri identice, deci ciphertext identic. Mesajul e
„criptat”, dar structura lui e la vedere.

**Când îl folosești / când NU:** practic niciodată pentru date reale. Singurele utilizări legitime sunt foarte specializate (de exemplu,
criptarea unei singure chei scurte, aleatorii). Dacă vezi ECB într-un proiect, e aproape sigur o greșeală.

**Greșeli clasice:** a alege ECB pentru că e „cel mai simplu” și biblioteca îl oferă primul. Simplu nu înseamnă sigur.

**Exemplu practic:** [../exemple/ecb_pinguin.py](../exemple/ecb_pinguin.py)

### CBC: blocurile legate în lanț

**Ce înseamnă numele:** **CBC** vine de la **C**ipher **B**lock **C**haining: „înlănțuirea blocurilor cifrate” (*chain* = lanț).

**Cum merge:** înainte de criptare, fiecare bloc de plaintext e combinat prin XOR cu blocul de ciphertext anterior. Primul bloc se combină
cu o valoare specială numită **IV** (mai jos). Astfel, același bloc de plaintext, aflat în poziții diferite, dă ciphertext diferit, pentru
că „vecinul” cu care e amestecat diferă.

Analogie: cutii legate cu lanțuri — fiecare cutie e încuiată în funcție de cum arată cutia dinaintea ei. Schimbi o cutie și se simte în tot
lanțul.

**Limite:** CBC ascunde tiparele, dar **nu autentifică** mesajul. Atacatorul poate modifica ciphertext-ul, iar decriptarea va produce un
plaintext modificat, fără alarmă. Mai mult, CBC e vulnerabil la atacuri de tip **padding oracle** („oracol de umplutură”: atacatorul află
plaintext-ul bit cu bit observând dacă serverul acceptă sau respinge completarea finală). De aceea CBC singur e considerat depășit pentru
proiecte noi; dacă e folosit, trebuie combinat cu un HMAC (**H**ash-based **M**essage **A**uthentication **C**ode, vezi capitolul 01), în
ordinea corectă: criptează, apoi sigilează.

### CTR: block cipher transformat în stream cipher

**Ce înseamnă numele:** **CTR** vine de la **C**oun**t**e**r**: „contor”, adică un numărător care crește: 0, 1, 2, 3...

**Cum merge:** în loc să cripteze mesajul direct, CTR criptează un contor: pornește de la o valoare inițială (nonce-ul), o criptează cu
cheia, obține un bloc de keystream, îl combină prin XOR cu blocul de mesaj. Apoi mărește contorul cu 1 și repetă.

Rezultatul: AES, un block cipher, se comportă ca un stream cipher. Nu e nevoie de padding, pentru că ultimul bloc de keystream poate fi
tăiat la lungimea exactă a mesajului.

**Limite:** ca CBC, CTR singur **nu autentifică**. Și, ca orice construcție bazată pe keystream, dacă refolosești aceeași combinație cheie +
contor inițial pentru două mesaje, keystream-ul se repetă și ambele mesaje se compromit (vezi secțiunea despre nonce).

### GCM: criptare + sigiliu, într-un singur mod

**Ce înseamnă numele:** **GCM** vine de la **G**alois/**C**ounter **M**ode: „modul Galois/contor”. **Galois** e numele matematicianului
francez Évariste Galois; numele lui e purtat de ramura de matematică folosită pentru sigiliu (câmpuri Galois, numite și câmpuri finite).
**Counter** e contorul din modul CTR, de mai sus.

**Cum merge:** GCM = CTR pentru criptare + un sigiliu de autentificare calculat peste ciphertext (și, opțional, peste date suplimentare
necriptate). La decriptare, sigiliul e verificat **înainte** de a accepta mesajul. Dacă cineva a schimbat un singur bit, verificarea eșuează
și mesajul e respins complet.

Analogie: cutie încuiată **și** sigilată cu ceară. Nu doar că nu poți citi biletul, dar orice încercare de a umbla în cutie rupe sigiliul,
iar destinatarul observă imediat.

**Când îl folosești:** AES-GCM e alegerea implicită modernă pentru criptare simetrică, mai ales unde procesorul are accelerare hardware
pentru AES (aproape toate calculatoarele și telefoanele moderne o au).

**Greșeli clasice:**

- Reutilizarea nonce-ului cu aceeași cheie. La GCM, asta e dezastruos: compromite ambele mesaje **și** permite falsificarea sigiliilor. Vezi
  secțiunea următoare.
- A accepta plaintext-ul înainte de verificarea sigiliului. Bibliotecile bune fac verificarea automat; nu o ocoli.

**Exemplu practic:** [../exemple/aes_gcm.py](../exemple/aes_gcm.py)

### Tabel comparativ al modurilor

| Mod | Ascunde tiparele? | Padding? | Autentifică? | Verdict |
| --- | --- | --- | --- | --- |
| ECB | Nu | Da | Nu | Nu folosi |
| CBC | Da | Da | Nu | Depășit; doar cu HMAC |
| CTR | Da | Nu | Nu | Doar cu autentificare separată |
| GCM | Da | Nu | Da | Recomandat |

## IV și nonce: sarea criptării

### Ce înseamnă numele

- **IV** vine de la **I**nitialization **V**ector: „vector de inițializare”. Un *vector* aici înseamnă pur și simplu un șir de valori (de
  octeți); *initialization* înseamnă „de pornire”. Deci: valoarea de pornire a criptării.
- **Nonce** e o prescurtare a expresiei englezești **n**umber used **once**: „număr folosit o singură dată”. Numele spune tot: trebuie
  folosit o dată și niciodată repetat cu aceeași cheie.

În practică, IV și nonce joacă roluri asemănătoare: sunt valori **publice**, trimise împreună cu ciphertext-ul, care fac ca aceeași cheie +
același mesaj să dea ciphertext diferit de fiecare dată. Diferența e de terminologie și de cerințe exacte, în funcție de mod:

- În CBC, IV-ul trebuie să fie **aleatoriu și imprevizibil**.
- În CTR și GCM, nonce-ul trebuie să fie **unic** pentru fiecare mesaj criptat cu aceeași cheie; poate fi un contor care crește, nu neapărat
  aleatoriu.

### Cum merge

Analogie: salt-ul din capitolul 01, dar pentru criptare. Fără nonce, criptarea aceluiași mesaj cu aceeași cheie ar da mereu același
ciphertext, iar atacatorul ar afla când trimiți același mesaj de două ori — o scurgere de informație serioasă.

Cu nonce unic, fiecare criptare e proaspătă: același mesaj, aceeași cheie, ciphertext complet diferit.

Nonce-ul nu e secret. Îl trimiți în clar, lângă ciphertext, pentru că destinatarul are nevoie de el la decriptare. Siguranța vine din cheie,
nu din ascunderea nonce-ului — exact principiul lui Kerckhoffs din capitolul 00.

### Când contează / când NU

Contează **întotdeauna** când criptezi mai mult de un mesaj cu aceeași cheie — adică aproape mereu. Regula de aur:

> Aceeași cheie + același nonce = dezastru. Niciodată.

De ce dezastru? La CTR, GCM și ChaCha20, keystream-ul depinde de cheie și nonce. Dacă ambele se repetă, keystream-ul se repetă. Atacatorul
combină cele două ciphertext-uri prin XOR, keystream-ul se anulează și rămâne XOR-ul celor două mesaje clare — din care, cu puțină muncă,
ambele mesaje pot fi reconstruite. La GCM e și mai rău: se compromite și cheia de autentificare, deci sigiliile pot fi falsificate.

Cum eviți asta, în practică:

- Generează nonce-ul aleatoriu, cu lungimea recomandată (12 octeți pentru GCM și ChaCha20-Poly1305), folosind sursa sigură de aleatoriu a
  sistemului.
- Sau folosește un contor care crește mereu și nu se resetează niciodată pentru aceeași cheie — mai greu de garantat decât pare, mai ales
  după reporniri.
- Sau folosește o variantă cu nonce lung, ca XChaCha20 (mai jos), unde nonce-ul aleatoriu e atât de lung încât coliziunea e practic
  imposibilă.

### Greșeli clasice

- Nonce fix, de exemplu `b"\x00" * 12`, „ca să fie simplu”.
- Nonce derivat din timp, cu rezoluție de o secundă: două mesaje în aceeași secundă = nonce repetat.
- A crede că nonce-ul trebuie ținut secret și a-l „proteja” în loc să protejezi cheia.

### Exemplu practic

- [../exemple/nonce_reutilizat.py](../exemple/nonce_reutilizat.py)

## Padding PKCS#7: umplutura ultimului bloc

### Ce înseamnă numele

**PKCS** vine de la **P**ublic-**K**ey **C**ryptography **S**tandards: „standarde de criptografie cu cheie publică”, o familie de standarde
publicate inițial de compania RSA Laboratories. **PKCS#7** e standardul numărul 7 din familie, care definește, printre altele, schema de
completare descrisă aici. (Aceeași schemă e descrisă și în PKCS#5; de aceea o vei vedea numită uneori PKCS#5/PKCS#7.)

**Padding** înseamnă „umplutură” — ca vata pusă într-o cutie ca obiectul să nu zdrăngănească.

### Cum merge

Modurile pe blocuri ca CBC cer ca mesajul să aibă lungime multiplă de 16 octeți. Dacă mesajul are, să zicem, 20 de octeți, lipsesc 12 octeți
până la 32 (două blocuri întregi).

PKCS#7 completează astfel: dacă lipsesc *n* octeți, adaugi *n* octeți, fiecare cu valoarea *n*.

```text
Mesaj:        20 de octeți
Lipsesc:      12 octeți
Padding:      0c 0c 0c 0c 0c 0c 0c 0c 0c 0c 0c 0c   (12 octeți cu valoarea 12)
```

La decriptare, citești ultimul octet, afli câți octeți de umplutură sunt și îi tai. Dacă mesajul are deja lungime multiplă de 16, se adaugă
un bloc întreg de padding (16 octeți cu valoarea 16), ca decriptarea să știe mereu că există umplutură de tăiat.

### Când îl folosești / când NU

- Îl folosești automat, prin bibliotecă, în modurile care cer padding (ECB, CBC).
- Nu ai nevoie de el în CTR, GCM sau ChaCha20: acolo keystream-ul se taie la lungimea exactă a mesajului.

### Greșeli clasice

- A verifica padding-ul și a raporta eroarea separat de alte erori („padding invalid” vs. „mesaj invalid”). Diferența de răspuns e exact
  „oracolul” folosit în atacurile padding oracle contra CBC. Cu GCM, problema dispare: sigiliul e verificat înainte de orice altceva.
- A inventa propria schemă de completare (de exemplu, zerouri la final). Atunci decriptarea nu mai știe unde se termină mesajul și unde
  începe umplutura.

## ChaCha20, Salsa20 și Poly1305

### Ce înseamnă numele

**ChaCha20** e numit după **cha-cha-cha**, dansul latino-american — pentru că algoritmul „dansează” cu biții, amestecându-i în pași ritmați
— plus **20**, numărul de runde de amestecare. A fost proiectat de **Daniel J. Bernstein**, criptograf și matematician american cunoscut
pentru proiectarea de algoritmi rapizi și pentru implementări atente la atacurile prin timp.

**Salsa20** e predecesorul lui ChaCha20, tot de Bernstein, numit după dansul **salsa**, tot cu 20 de runde. ChaCha20 e o îmbunătățire a lui
Salsa20: amestecă mai bine biții pe rundă, deci oferă siguranță mai mare la aceeași viteză.

**Poly1305** e un algoritm de autentificare (sigiliu), tot de Bernstein. Numele: **Poly** vine de la *polynomial*, „polinom” — sigiliul se
calculează evaluând un polinom matematic — iar **1305** vine de la numărul prim folosit în calcule, 2^130 − 5.

### Cum merge

ChaCha20 e un **stream cipher**: din cheie (256 de biți) și nonce (96 de biți, adică 12 octeți, în varianta standard), generează keystream
prin runde de operații simple: adunări, XOR-uri și rotații de biți. Nu folosește tabele de înlocuire ca AES, ceea ce îl face rapid în
software obișnuit, fără nevoie de instrucțiuni hardware speciale, și natural rezistent la atacurile prin măsurarea timpului.

Poly1305 produce sigiliul: un cod de autentificare de 16 octeți, calculat cu o cheie de unică folosință derivată din cheia principală.

Combinația **ChaCha20-Poly1305** leagă cele două piese: ChaCha20 criptează, Poly1305 sigilează. Rezultatul e o construcție **AEAD** (vezi
mai jos), echivalentul modern al lui AES-GCM.

### XChaCha20: nonce-ul lung

**XChaCha20** e varianta cu nonce extins: **X** vine de la *extended*, „extins”. Nonce-ul are 24 de octeți în loc de 12. Cu un nonce atât de
lung, generarea aleatorie e sigură chiar și pentru volume uriașe de mesaje, fără grija coliziunilor. Combinația XChaCha20-Poly1305 e foarte
populară în biblioteci moderne (de exemplu, în libsodium, unde e alegerea implicită pentru criptare autentificată).

### Când le folosești / când NU

- **ChaCha20-Poly1305:** alegere excelentă oriunde, mai ales pe dispozitive fără accelerare hardware AES (telefoane ieftine, sisteme
  înglobate). E folosit, printre altele, în protocolul **TLS** (**T**ransport **L**ayer **S**ecurity, „securitatea stratului de transport” —
  lacătul din browser) și în aplicații de mesagerie.
- **Salsa20:** corect și sigur încă, dar ChaCha20 îl înlocuiește în proiectele noi.
- **ChaCha20 singur, fără Poly1305:** nu, în proiecte noi. Criptarea fără sigiliu lasă mesajul modificabil nedetectat.

### Greșeli clasice

- Aceeași ca la GCM: nonce reutilizat cu aceeași cheie. Keystream-ul se repetă, mesajele se compromit.
- A crede că „20 de runde” înseamnă „de 20 de ori mai sigur” decât ceva cu o rundă. Rundele sunt pași de amestecare; siguranța vine din
  proiectarea întreagă, verificată de comunitate.

### Exemplu practic

- [../exemple/chacha20_poly1305.py](../exemple/chacha20_poly1305.py)

## AEAD: criptare autentificată

### Ce înseamnă numele

**AEAD** vine de la **A**uthenticated **E**ncryption with **A**ssociated **D**ata: „criptare autentificată cu date asociate”.

- **Authenticated Encryption** = criptare + sigiliu, împreună.
- **Associated Data** = date suplimentare care nu sunt criptate, dar sunt acoperite de sigiliu. De exemplu, un antet de protocol: vrei să-l
  citești fără decriptare, dar vrei să știi dacă a fost modificat.

### Cum merge

O construcție AEAD primește: cheia, nonce-ul, plaintext-ul și, opțional, datele asociate. Produce: ciphertext-ul și sigiliul (numit **tag**,
„etichetă”, în engleză).

La decriptare, sigiliul e verificat peste ciphertext **și** peste datele asociate. Dacă orice bit s-a schimbat — în mesaj sau în antet —
decriptarea eșuează complet și nu primești nimic. Nu există „mesaj parțial corect”.

AES-GCM și ChaCha20-Poly1305 sunt ambele AEAD. Asta e forma modernă, corectă, de criptare simetrică: **nu mai criptezi niciodată fără
autentificare**.

### Când îl folosești / când NU

- Îl folosești implicit, mereu, pentru criptare simetrică nouă.
- Nu ai nevoie de date asociate? Le lași goale. Sigiliul tot protejează mesajul.

### Greșeli clasice

- A ignora eroarea de verificare a sigiliului și a folosi plaintext-ul oricum („a eșuat verificarea, dar mesajul pare lizibil”). Dacă
  sigiliul nu se potrivește, mesajul e respins. Punct.
- A pune date sensibile în datele asociate, crezând că sunt criptate. Nu sunt: sunt doar sigilate, rămân citibile.

## DES, 3DES și RC4: morți, dar e bine să-i recunoști

### DES și 3DES

**Ce înseamnă numele:** **DES** vine de la **D**ata **E**ncryption **S**tandard: „standardul de criptare a datelor”. A fost standardul
american din 1977 până la venirea AES. **3DES** înseamnă DES aplicat de **3** ori la rând, cu chei diferite (se mai numește și Triple DES,
„DES triplu”).

**Cum merge și de ce a murit:** DES are blocuri de 64 de biți și o cheie de doar **56 de biți** efectivi. În 1977, 56 de biți păreau mulți.
Azi, o mașină specializată poate încerca toate cheile DES în câteva ore sau mai puțin. DES e spart prin forță brută, pur și simplu pentru că
cheia e prea scurtă.

3DES a fost cârpeala: aplici DES de trei ori (criptează, decriptează, criptează) cu două sau trei chei, ca să mărești siguranța fără a
schimba hardware-ul existent. A funcționat o vreme, dar e lent, iar blocul de 64 de biți e mic pentru volumele moderne de date (coliziunile
apar după cantități de date atinse în practică — atacul Sweet32). NIST a retras 3DES din uz pentru criptare nouă.

**Verdict:** DES și 3DES sunt morți pentru proiecte noi. Dacă le întâlnești într-un sistem vechi, planul e migrarea la AES sau ChaCha20, nu
„încă un strat de DES”.

### RC4

**Ce înseamnă numele:** **RC4** vine de la **R**ivest **C**ipher **4**: „cifrul lui Rivest, numărul 4”. Ronald Rivest e același criptograf
care a proiectat MD5. RC4 a fost, ani de zile, cel mai folosit stream cipher din lume: simplu, rapid, prezent în protocoale vechi de Wi-Fi
și în versiuni vechi de TLS.

**De ce a murit:** keystream-ul lui RC4 nu e suficient de aleatoriu. Primii octeți ai fluxului sunt părtinitori statistic, iar cu destule
mesaje criptate cu chei înrudite, atacatorii pot recupera plaintext-uri. Atacurile au devenit practice, iar RC4 a fost interzis explicit în
TLS modern.

**Verdict:** RC4 e mort. Nu-l folosi, nici măcar „pentru ceva neserios” — obiceiul prost se mută ușor în proiecte serioase.

### Greșeli clasice

- „Sistemul e vechi, dar 3DES încă ține.” Ține până la primul audit sau primul atac. Migrează.
- A alege un algoritm pentru că „e simplu de implementat” (RC4 are vreo 10 linii de cod). Simplitatea implementării nu compensează defectele
  de proiectare.

## Rezumatul capitolului

- Criptare simetrică: aceeași cheie încuie și descuie. Rapidă și sigură, dar cheia trebuie distribuită în siguranță.
- **Block cipher** (AES): bucăți fixe de 128 de biți. **Stream cipher** (ChaCha20): flux de keystream combinat prin XOR.
- **AES** = Advanced Encryption Standard, algoritmul Rijndael, chei de 128/192/256 de biți.
- Moduri: **ECB** arată tiparele (pinguinul!), **CBC** leagă blocurile dar nu autentifică, **CTR** transformă AES în stream cipher, **GCM**
  adaugă sigiliul. Alege GCM.
- **Nonce** = număr folosit o singură dată. Reutilizarea cu aceeași cheie e dezastruoasă.
- **Padding PKCS#7**: umplutură pentru ultimul bloc, în modurile care o cer.
- **ChaCha20-Poly1305** și **AES-GCM** sunt construcțiile **AEAD** moderne: criptare + sigiliu, mereu împreună.
- **DES, 3DES, RC4**: morți. Recunoaște-i, nu-i folosi.

## Exercițiu scurt

Fără soluție aici (soluțiile sunt într-un fișier separat):

1. Criptează, cu exemplul practic, o imagine simplă (de exemplu, un dreptunghi alb pe fundal negru) în modurile ECB și GCM. Ce observi la
   fiecare și de ce?
2. Un coleg criptează două mesaje diferite cu AES-GCM, aceeași cheie și același nonce, „pentru că nonce-ul e public, deci nu contează”.
   Explică-i, în câteva propoziții, ce poate face atacatorul și ce ar fi trebuit să facă colegul în loc.
3. Pentru fiecare situație, alege AES-GCM sau ChaCha20-Poly1305 și justifică într-o propoziție: (a) server cu procesor modern, cu accelerare
   AES; (b) dispozitiv mic, fără accelerare hardware, pe baterie; (c) bibliotecă ce oferă XChaCha20-Poly1305 implicit.
