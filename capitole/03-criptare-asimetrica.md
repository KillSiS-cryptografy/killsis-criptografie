# 03 — Criptare asimetrică: cutia poștală cu două chei

## Analogia simplă, ca pentru un copil de 5 ani

Imaginează-ți o cutie poștală specială, pusă în fața casei tale.

Cutia are o fantă îngustă sus. Oricine trece pe stradă poate băga o scrisoare prin fantă. Nu trebuie să te cunoască. Nu trebuie să-ți ceară voie. Nu are nevoie de nicio cheie ca să pună scrisoarea înăuntru.

Dar cutia are și o ușiță încuiată. Numai tu ai cheia de la ușiță. Numai tu poți deschide cutia și scoate scrisorile.

Deci ai două lucruri diferite:

- fanta publică, pe care o poate folosi toată lumea;
- cheia privată, pe care o ai numai tu.

Asta este ideea de bază din criptarea asimetrică. „Asimetric” înseamnă „nu la fel pe ambele părți”. O parte face un lucru, cealaltă parte face lucrul invers.

Mai există o analogie bună: strângerea secretă de mână.

Tu și prietenul tău aveți o strângere de mână specială. Dacă cineva o vede o dată, nu o poate copia perfect ușor? Aici analogia începe să mintă puțin, deci o folosim cu grijă. În criptografia reală, secretul nu e mișcarea văzută de toți. Secretul e o informație pe care numai tu o știi. Publicul vede rezultatul, dar nu poate merge înapoi la secret.

A treia analogie, pentru schimbul de chei, e amestecul de vopsele. O vom folosi mai jos, la Diffie-Hellman. Tu amesteci o culoare secretă cu o culoare publică. Prietenul tău face la fel, cu culoarea lui secretă. Schimbați amestecurile între voi. Fiecare adaugă din nou culoarea lui secretă. La final, amândoi ajungeți la exact aceeași culoare finală. Cine a privit de pe margine a văzut amestecurile intermediare. Dar nu poate „desface” vopseaua ca să afle culorile secrete.

Reține ideea mare:

> Public = poate fi arătat tuturor.
> Privat = rămâne numai la tine, niciodată nu se trimite.

## Cum funcționează de fapt

În criptarea simetrică, din capitolul anterior, era o singură cheie. Aceeași cheie închidea și deschidea mesajul. Problema era: cum îi dai cheia celuilalt, fără să o vadă altcineva?

Criptarea asimetrică rezolvă problema cu o pereche de chei:

| Cheie | Cine o știe | La ce folosește |
|---|---|---|
| Cheia publică | toată lumea | criptează mesaje pentru tine; verifică semnăturile tale |
| Cheia privată | numai tu | decriptează mesajele tale; creează semnăturile tale |

Cheile sunt legate matematic între ele. Ce închide cheia publică, deschide numai cheia privată pereche. Ce semnează cheia privată, verifică cheia publică pereche.

Nu poți calcula cheia privată din cheia publică. Cel puțin, nu într-un timp rezonabil, cu calculatoarele de azi. Toată siguranța stă în această dificultate matematică.

Atenție la o greșeală foarte răspândită:

- Criptarea răspunde la întrebarea: „Cine poate citi asta?”
- Semnătura răspunde la întrebarea: „Cine a scris asta și a fost modificat?”

Sunt două folosiri diferite ale aceleiași idei de pereche de chei. Nu le amesteca.

În practică, aproape niciodată nu criptezi un fișier mare direct asimetric. E lent și are limite de mărime. În schimb, procedeul normal este hibrid:

1. Generezi o cheie simetrică aleatorie, pentru o singură sesiune.
2. Criptezi mesajul mare cu cheia simetrică, rapid.
3. Criptezi doar cheia simetrică mică, cu cheia publică a destinatarului.
4. Trimiți ambele bucăți.
5. Destinatarul deschide cheia simetrică cu cheia lui privată.
6. Apoi decriptează mesajul mare cu cheia simetrică.

Exact așa funcționează, în linii mari, multe protocoale reale.

## RSA

### Ce înseamnă numele

RSA vine de la numele celor trei inventatori:

- **R**ivest,
- **S**hamir,
- **A**dleman.

Este unul dintre cele mai vechi sisteme asimetrice folosite pe scară largă. A fost publicat în 1977.

### Cum merge

Alegi două numere prime foarte mari, secrete. Le înmulțești între ele. Produsul devine parte din cheia publică.

Înmulțirea a două numere mari e ușoară pentru calculator. Drumul invers e greu. Adică: dat produsul, găsește cele două numere prime inițiale. Această operație inversă se numește **factorizare** (în engleză, *factoring*). Factorizarea unui număr cu sute de cifre este, azi, practic imposibilă într-un timp util, dacă numărul a fost ales corect.

Deci:

- cheia publică conține produsul mare;
- cheia privată conține informația care te ajută să desfaci operația;
- cine nu știe numerele prime inițiale rămâne blocat la factorizare.

O cheie RSA modernă are, de obicei, 2048 sau 3072 de biți. Un bit este cea mai mică unitate de informație: 0 sau 1. Cu cât cheia e mai mare, cu atât factorizarea e mai grea. Dar și operațiile devin mai lente.

### Padding-ul: de ce nu criptezi „gol”

RSA brut, aplicat direct pe mesaj, are probleme serioase. Același mesaj ar da mereu același text criptat. Atacatorul ar putea ghici mesaje scurte și le-ar putea compara.

De aceea, înainte de criptare, mesajul primește un „ambalaj” aleatoriu. Acest ambalaj se numește **padding**, adică umplutură structurată.

Standardul modern pentru criptare RSA se numește OAEP. OAEP vine de la *Optimal Asymmetric Encryption Padding*, adică „umplutură optimă pentru criptare asimetrică”.

OAEP adaugă aleatoriu și verificări de integritate. Același mesaj, criptat de două ori, dă rezultate diferite. Iar un text criptat modificat pe drum este respins la decriptare.

Regula simplă:

> Nu folosi niciodată RSA fără padding.
> Nu inventa tu padding-ul. Folosește OAEP, din biblioteca standard.

### Când folosești RSA și când nu

Folosește RSA când:

- ai nevoie de compatibilitate cu sisteme vechi;
- semnezi sau verifici în sisteme care cer RSA;
- criptezi o cheie mică de sesiune, cu OAEP.

Nu folosi RSA când:

- vrei să criptezi fișiere mari direct;
- poți folosi curbe eliptice moderne, mai mici și mai rapide;
- ai tentația să-l implementezi singur, de la zero, pentru producție.

### Greșeli clasice la RSA

- Cheie prea mică, de exemplu 1024 de biți. Azi e considerată slabă.
- RSA fără padding sau cu padding vechi, vulnerabil.
- Aceeași pereche de chei folosită peste tot, ani de zile.
- Cheia privată trimisă prin e-mail, chat sau pusă în cod.

Exemplu practic: [rsa_baza.py](../exemple/rsa_baza.py)

## ECC: criptografia pe curbe eliptice

### Ce înseamnă numele

ECC vine de la *Elliptic Curve Cryptography*, adică „criptografie pe curbe eliptice”.

O curbă eliptică este, simplificat, o ecuație de forma:

```text
y² = x³ + ax + b
```

Nu trebuie să memorezi ecuația. Important este ce se întâmplă pe curbă: poți „aduna” puncte între ele, după reguli speciale. Poți aduna un punct cu el însuși de foarte multe ori.

Operația ușoară: pornești de la un punct public și îl „înmulțești” cu un număr secret mare. Rezultatul este cheia ta publică.

Operația grea: vezi punctul de pornire și rezultatul, dar nu poți afla numărul secret folosit. Aceasta se numește problema logaritmului discret pe curbă eliptică.

Analogie: e ca și cum ai amesteca vopsea de multe ori. Amestecarea e ușoară. Desfacerea amestecului, ca să afli rețeta exactă, e practic imposibilă.

### De ce sunt curbele populare

O cheie pe curbă eliptică poate fi mult mai mică decât o cheie RSA, pentru un nivel similar de siguranță.

| Sistem | Mărime tipică a cheii | Observație |
|---|---|---|
| RSA | 2048–3072 biți | vechi, compatibil, mai lent |
| Curbă eliptică | 256 biți | mic, rapid, modern |

Chei mai mici înseamnă mesaje mai mici și calcule mai rapide. Asta contează mult pe telefoane și pe dispozitive slabe.

### Curbe cunoscute

**P-256** este o curbă standardizată de o instituție americană de standarde. Numele se desface așa:

- „P” vine de la *prime*, adică un câmp construit peste un număr prim;
- „256” este mărimea, în biți, a acelui număr prim.

Deci P-256 înseamnă, pe scurt: „curba peste număr prim, de 256 de biți”.

**secp256k1** este curba folosită de Bitcoin, printre altele. Numele se desface pe bucăți:

- „sec” vine de la *Standards for Efficient Cryptography*, adică „standarde pentru criptografie eficientă”;
- „p” înseamnă din nou câmp peste număr prim;
- „256” este mărimea în biți;
- „k” înseamnă *Koblitz*, numele unei familii speciale de curbe;
- „1” este numărul variantei.

**Curve25519** este o curbă modernă, proiectată pentru siguranță și viteză. Numele vine de la numărul prim folosit în ecuație: 2 la puterea 255, minus 19. De aici „25519”.

Curve25519 este gândită ca să fie greu de folosit greșit. Asta e o calitate uriașă în criptografie. Multe sisteme au căzut nu din cauza matematicii, ci din cauza implementărilor greșite.

### Când folosești ECC și când nu

Folosește ECC când:

- construiești ceva nou și biblioteca ta o suportă bine;
- vrei chei mici și operații rapide;
- folosești protocoale moderne, care o cer oricum.

Nu folosi ECC când:

- sistemul cu care vorbești acceptă doar RSA;
- ai tentația să-ți inventezi propria curbă. Nu face asta niciodată.

### Greșeli clasice la ECC

- Alegerea unei curbe inventate sau obscure.
- Refolosirea aceluiași număr aleatoriu secret în semnături. Asta poate dezvălui cheia privată. Vom reveni la semnături.
- Acceptarea de puncte primite de la rețea fără verificare, în implementări scrise de mână.

## Diffie-Hellman: amestecul de vopsele

### Ce înseamnă numele

DH vine de la *Diffie-Hellman*, numele celor doi inventatori: Whitfield Diffie și Martin Hellman.

DH nu criptează mesaje direct. DH face altceva, la fel de important: doi oameni, care nu s-au întâlnit niciodată, ajung la același secret comun, vorbind printr-un canal pe care îl poate asculta oricine.

### Analogia cu vopseaua

1. Tu și prietenul tău cădeți de acord asupra unei culori publice. Să zicem galben. Toată lumea o poate ști.
2. Tu alegi o culoare secretă, numai a ta. Să zicem roșu.
3. Prietenul alege culoarea lui secretă. Să zicem albastru.
4. Tu amesteci galben cu roșu și îi trimiți amestecul.
5. El amestecă galben cu albastru și îți trimite amestecul lui.
6. Tu adaugi roșul tău secret peste amestecul primit de la el.
7. El adaugă albastrul lui secret peste amestecul primit de la tine.
8. Amândoi obțineți galben + roșu + albastru. Exact aceeași culoare finală.

Un spion a văzut galbenul și cele două amestecuri. Dar nu poate desface vopseaua. Nu poate afla roșul sau albastrul secret. Deci nu poate construi culoarea finală.

### Cum merge de fapt, cu numere

În DH original, culorile sunt înlocuite cu numere.

- Există un număr prim mare public și un număr de pornire public.
- Tu alegi un exponent secret și ridici numărul de pornire la puterea lui.
- Trimiți rezultatul. Acesta e „amestecul” tău public.
- Prietenul face la fel, cu exponentul lui secret.
- Fiecare ridică amestecul primit la puterea propriului exponent secret.
- Amândoi ajungeți la același număr final.

Operația ușoară este ridicarea la putere, cu rest împărțit la numărul prim. Operația grea este drumul invers: dat rezultatul, află exponentul secret. Aceasta este problema logaritmului discret.

Secretul comun obținut nu se folosește direct ca cheie, de obicei. Se trece printr-o funcție care îl transformă într-o cheie curată. Despre asta vorbim în capitolul următor, la KDF, adică *Key Derivation Function*, „funcție de derivare a cheilor”.

### Limita importantă a lui DH simplu

DH simplu te apără de un spion care doar ascultă. Nu te apără de un impostor activ, aflat la mijloc. Impostorul poate face un schimb DH separat cu tine și alt schimb DH separat cu prietenul tău. Apoi citește și retraduce totul între voi. Acesta se numește atac „omul din mijloc” (în engleză, *man-in-the-middle*).

De aceea, schimbul de chei trebuie autentificat. Adică trebuie să știi sigur cu cine vorbești. Aici intră semnăturile și certificatele, mai jos.

Exemplu practic, cu numere mici de jucărie: [diffie_hellman_jucarie.py](../exemple/diffie_hellman_jucarie.py)

Atenție: numerele mici din exemplu sunt doar pentru învățare. În realitate se folosesc numere uriașe sau curbe eliptice.

## ECDH și X25519

### Ce înseamnă numele

ECDH vine de la *Elliptic Curve Diffie-Hellman*, adică „Diffie-Hellman pe curbă eliptică”.

Este aceeași idee ca DH, cu amestec de vopsele, dar făcută cu puncte pe o curbă eliptică, nu cu numere mari ridicate la putere. Rezultatul: chei mai mici, calcule mai rapide, siguranță similară.

**X25519** este numele concret al funcției de schimb de chei construite pe Curve25519. „X” vine de la *exchange*, adică „schimb” în engleză. „25519” vine de la numărul prim 2 la puterea 255 minus 19, același ca la Curve25519.

Deci, pe scurt:

- Curve25519 este curba;
- X25519 este schimbul de chei făcut pe acea curbă.

### Cum merge

1. Generezi o cheie privată aleatorie.
2. Calculezi cheia publică pereche, pe curbă.
3. Trimiteți-vă cheile publice unul altuia.
4. Fiecare combină cheia lui privată cu cheia publică a celuilalt.
5. Amândoi obțineți același secret comun.
6. Secretul comun se transformă în chei de sesiune, printr-un KDF.

X25519 este azi alegerea implicită în foarte multe protocoale moderne. Este rapid, are chei de doar 32 de octeți și este proiectat să fie greu de implementat greșit. Un octet este un grup de 8 biți.

### Când folosești și când nu

Folosește X25519 când construiești un protocol nou sau când biblioteca/protocolul îl oferă ca opțiune modernă.

Nu inventa tu schimbul de chei de la zero pentru producție. Folosește biblioteca standard sau una verificată.

Greșeală clasică: folosești secretul comun brut direct ca cheie, fără să-l treci printr-un KDF. Capitolul următor explică de ce e greșit.

Exemplu practic: [x25519_schimb.py](../exemple/x25519_schimb.py)

## Semnături digitale

### Analogia simplă

O semnătură pe hârtie spune: „Eu am scris asta.” Dar o semnătură pe hârtie se poate copia.

Semnătura digitală e mai bună. Ea leagă matematic trei lucruri:

- mesajul exact;
- cheia privată a semnatarului;
- o dovadă pe care o poate verifica oricine, cu cheia publică.

Dacă schimbi o singură literă din mesaj, semnătura nu se mai potrivește. Dacă nu ai cheia privată, nu poți crea o semnătură validă.

Analogie: e ca un sigiliu de ceară imposibil de copiat, care se rupe vizibil dacă deschizi sau modifici scrisoarea.

### Cum merge

1. Mesajul este trecut printr-o funcție de amprentare (hash), care produce o amprentă scurtă și fixă ca mărime.
2. Semnatarul semnează amprenta cu cheia lui privată.
3. Verificatorul recalculează amprenta mesajului primit.
4. Verificatorul verifică semnătura cu cheia publică a semnatarului.
5. Dacă mesajul a fost modificat, amprenta diferă și verificarea pică.

Observă: semnătura nu ascunde mesajul. Mesajul poate fi citit de toată lumea. Semnătura dovedește doar originea și integritatea. Dacă vrei și secret, criptezi separat.

### DSA, ECDSA, EdDSA, Ed25519

**DSA** vine de la *Digital Signature Algorithm*, adică „algoritm de semnătură digitală”. Este un standard mai vechi, bazat pe logaritm discret cu numere mari. Azi este rar ales pentru proiecte noi.

**ECDSA** vine de la *Elliptic Curve Digital Signature Algorithm*, adică „algoritm de semnătură digitală pe curbă eliptică”. Este varianta DSA mutată pe curbe eliptice. Este foarte răspândit, inclusiv în Bitcoin și în multe certificate. Are însă o capcană celebră: fiecare semnătură are nevoie de un număr aleatoriu secret, unic. Dacă refolosești același număr aleatoriu la două mesaje, un atacator poate calcula cheia ta privată din cele două semnături. S-a întâmplat în lumea reală, nu doar în teorie.

**EdDSA** vine de la *Edwards-curve Digital Signature Algorithm*, adică „algoritm de semnătură digitală pe curbă Edwards”. Curbele Edwards sunt o familie specială de curbe eliptice, numite după matematicianul Harold Edwards.

**Ed25519** este varianta concretă și populară de EdDSA, construită pe o curbă legată de același număr prim 2 la puterea 255 minus 19. De aici „25519” din nume. „Ed” vine de la Edwards.

Avantajul mare al lui Ed25519: numărul aleatoriu intern este derivat determinist din cheie și mesaj. Adică nu depinzi de un generator aleatoriu perfect la fiecare semnare. Capcana clasică ECDSA dispare, în mare parte. În plus, este rapid și are semnături și chei mici.

### Când folosești ce

| Algoritm | Situație tipică |
|---|---|
| DSA | doar compatibilitate veche |
| ECDSA | sisteme existente care îl cer, de exemplu P-256 |
| Ed25519 | alegerea modernă implicită pentru proiecte noi |

Greșeli clasice la semnături:

- Semnezi ceva fără să verifici ce semnezi.
- Verifici semnătura, dar ignori rezultatul verificării.
- Crezi că semnătura înseamnă criptare. Nu înseamnă.
- Ai încredere în cheia publică primită, fără să verifici a cui este. Asta ne duce la certificate.

Exemplu practic: [ed25519_semnatura.py](../exemple/ed25519_semnatura.py)

## Certificate, PKI și CA

### Problema

Primești o cheie publică de pe internet. Cheia spune: „Eu sunt cheia băncii tale.” Dar de unde știi că e adevărat? Oricine poate genera o pereche de chei și poate pretinde că este banca.

Ai nevoie de cineva de încredere care să spună: „Am verificat. Cheia aceasta chiar aparține băncii.”

### Ce înseamnă numele

Un **certificat** este un document digital semnat, care leagă o identitate de o cheie publică. De exemplu: „domeniul acesta” este legat de „cheia publică aceasta”.

**CA** vine de la *Certificate Authority*, adică „autoritate de certificare”. CA este organizația care verifică identitatea și semnează certificatul cu cheia ei privată.

**PKI** vine de la *Public Key Infrastructure*, adică „infrastructura de chei publice”. PKI este tot sistemul: autorități, certificate, reguli, verificări și liste de certificate revocate. Revocat înseamnă „anulat înainte de termen”, de exemplu pentru că o cheie privată a fost furată.

### Analogia simplă

Certificatul e ca un buletin de identitate. Buletinul leagă numele tău de fotografia ta. Nu îl crezi pentru că hârtia arată frumos. Îl crezi pentru că l-a emis o autoritate, cu ștampila și semnătura ei, greu de falsificat.

La fel, certificatul leagă un nume de o cheie publică. Semnătura CA-ului este ștampila.

### Cum merge verificarea

1. Browserul tău primește certificatul site-ului.
2. Certificatul conține numele site-ului și cheia lui publică.
3. Certificatul este semnat de un CA intermediar.
4. Certificatul intermediar este semnat de un CA rădăcină.
5. CA-urile rădăcină de încredere sunt deja instalate în sistemul tău.
6. Browserul verifică lanțul de semnături, până la rădăcină.
7. Browserul verifică numele, data de expirare și revocarea.
8. Dacă totul e în regulă, cheia publică este acceptată ca autentică.

Dacă ceva nu se potrivește, browserul arată un avertisment mare. Nu îl ignora. Avertismentul înseamnă, de obicei, că nu poți fi sigur cu cine vorbești de fapt.

### Greșeli clasice

- Dezactivezi verificarea certificatelor „ca să meargă codul”. Atunci ai criptare, dar fără autentificare. Omul din mijloc îți mulțumește.
- Ai încredere în orice CA, fără să înțelegi lanțul.
- Uiți de expirare și de revocare.

## TLS și HTTPS

### Ce înseamnă numele

**TLS** vine de la *Transport Layer Security*, adică „securitatea stratului de transport”. Este protocolul care securizează comunicația dintre două programe. Un protocol este un set de reguli de conversație, stabilite dinainte.

Numele vechi al protocolului era **SSL**, de la *Secure Sockets Layer*, adică „strat de socluri securizate”. SSL este azi depășit și nesigur. Când oamenii spun azi „certificat SSL”, de obicei vorbesc, de fapt, despre TLS.

**HTTPS** vine de la *HTTP over TLS*, adică „HTTP peste TLS”. HTTP este protocolul obișnuit al paginilor web, de la *HyperText Transfer Protocol*, adică „protocol de transfer de hipertext”. HTTPS este același HTTP, dar purtat printr-un tunel TLS criptat.

Lacătul din browser înseamnă, în esență, HTTPS funcțional.

### Strângerea de mână TLS, simplificată

Deschiderea unei conexiuni TLS se numește *handshake*, adică „strângere de mână”. Iată varianta simplificată, pas cu pas:

1. Clientul spune „salut” și listează algoritmii pe care îi știe. Clientul este programul care începe conversația, de exemplu browserul.
2. Serverul răspunde „salut”, alege algoritmii și își trimite certificatul, cu cheia lui publică. Serverul este programul care răspunde, de exemplu site-ul.
3. Clientul verifică certificatul: lanț, nume, expirare. Acum știe sigur cu cine vorbește.
4. Clientul și serverul fac un schimb de chei efemer, de obicei X25519 sau ECDH pe P-256. Efemer înseamnă „de scurtă durată, folosit o singură dată”.
5. Din secretul comun obținut, amândoi derivă chei de sesiune. Derivarea se face cu un KDF, explicat în capitolul următor.
6. Serverul semnează datele strângerii de mână, ca să dovedească că deține cheia privată din certificat.
7. Amândoi trimit un mesaj de confirmare: „am aceleași chei”.
8. De aici înainte, tot traficul este criptat simetric, rapid, cu cheile de sesiune.

Observă împărțirea muncii:

- asimetricul autentifică și stabilește secretul inițial;
- simetricul cară datele, rapid;
- semnătura dovedește identitatea;
- certificatul leagă identitatea de cheia publică.

### Când folosești TLS și când nu

Folosește TLS aproape mereu când datele trec printr-o rețea pe care nu o controlezi complet. Adică, practic, mereu pe internet.

Nu inventa propriul protocol „ca TLS, dar mai simplu”. TLS a fost atacat și reparat timp de zeci de ani. Varianta ta simplă va avea, aproape sigur, găuri.

Greșeli clasice:

- Folosești versiuni vechi, SSL sau TLS foarte vechi.
- Nu verifici certificatul și numele site-ului.
- Crezi că lacătul înseamnă „site-ul e cinstit”. Nu. Lacătul înseamnă doar „vorbești criptat cu acel domeniu”. Un site de phishing poate avea și el lacăt valid. Phishing înseamnă o pagină falsă care imită una reală, ca să-ți fure datele.

## Rezumat rapid

| Concept | O frază |
|---|---|
| Cheie publică | fanta cutiei poștale; o știe toată lumea |
| Cheie privată | cheia ușiței; o ai numai tu |
| RSA | siguranță din factorizarea numerelor mari |
| OAEP | ambalajul aleatoriu obligatoriu pentru RSA |
| ECC | siguranță din puncte pe curbe eliptice |
| DH | secret comun prin amestec de „vopsele” |
| X25519 | schimb modern de chei pe Curve25519 |
| Semnătură | dovedește autorul și că mesajul nu s-a schimbat |
| Ed25519 | semnătură modernă, rapidă, greu de greșit |
| Certificat | buletin care leagă un nume de o cheie publică |
| CA | autoritatea care semnează certificate |
| PKI | tot sistemul de încredere din jurul certificatelor |
| TLS | protocolul tunelului criptat și autentificat |
| HTTPS | pagini web purtate prin tunelul TLS |

## Exercițiu scurt

Fără să cauți soluția, răspunde în scris, cu cuvintele tale:

1. Prietenul tău îți trimite cheia lui publică printr-un chat nesigur. Ce poate face un impostor aflat la mijloc, și ce ai putea face ca să verifici cheia?
2. Un site are lacăt valid, dar îți cere parola băncii pe un domeniu pe care nu-l recunoști. Ce îți garantează lacătul și ce nu îți garantează?
3. De ce nu criptezi un film de 2 gigaocteți direct cu RSA? Descrie procedeul hibrid, în maximum cinci pași.
