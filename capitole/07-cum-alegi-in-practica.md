# 07 — Cum alegi în practică

> Ai învățat ce există și cum se sparge. Capitolul ăsta e partea de „bine, și
> eu ce folosesc luni dimineață?". Răspunsul scurt: **nu inventa, alege din
> lista scurtă de mai jos și folosește o bibliotecă matură.**

Prescurtări din acest capitol, explicate din start:

- **MITM** = *man-in-the-middle*, „omul din mijloc" — atacatorul interpus între
  cele două părți care comunică.
- **NIST** = *National Institute of Standards and Technology*, Institutul
  Național de Standarde și Tehnologie din SUA, cel care standardizează
  algoritmii (AES, SHA, ML-KEM, ML-DSA).
- **ML-KEM** = *Module-Lattice-Based Key-Encapsulation Mechanism*, mecanism de
  încapsulare a cheii bazat pe rețele modulare — numele NIST pentru **Kyber**,
  folosit la stabilirea unei chei comune rezistente la calculatoare cuantice.
- **ML-DSA** = *Module-Lattice-Based Digital Signature Algorithm*, algoritm de
  semnătură digitală bazat pe rețele modulare — numele NIST pentru
  **Dilithium**, semnături rezistente la calculatoare cuantice.
- **Algoritmul Shor**: algoritm cuantic care sparge RSA și criptografia pe
  curbe eliptice (factorizare și logaritm discret).
- **Algoritmul Grover**: algoritm cuantic care accelerează căutarea prin forță
  brută și înjumătățește securitatea efectivă, în biți, a cheilor simetrice.
- **Side channel** = „canal lateral": scurgere de informație pe lângă mesaj —
  timp, consum de curent, cache.
- **Timing attack** = atac prin măsurarea timpului de răspuns.
- **Padding oracle** = „oracol de umplutură": sistem care trădează dacă
  umplutura unui mesaj decriptat e validă, permițând recuperarea textului clar.
- **Replay** = „reluare": retrimiterea unui mesaj vechi, valid, ca și cum ar fi nou.
- **Downgrade** = „retrogradare": forțarea părților să folosească o variantă
  mai veche și mai slabă a protocolului.

---

## 1. Tabelul de decizie

**Analogie.** Nu-ți construiești singur ciocanul, șurubelnița și bormașina.
Ai o trusă cu câteva unelte bune și știi care e pentru ce. Criptografia
practică e la fel: puține unelte, alese corect.

| Ce vrei să faci | Alege | De ce, pe scurt |
|---|---|---|
| Stochezi parole de utilizatori | **Argon2id** (cu salt unic) | Lent și consumator de memorie, deci scump de ghicit offline; câștigătorul concursului de hash-uri pentru parole, recomandat de OWASP |
| Criptezi fișiere / date cu o cheie | **AES-256-GCM** sau **XChaCha20-Poly1305** | Criptare autentificată (AEAD): confidențialitate + detectarea modificărilor. XChaCha20 are nonce mare (192 biți), mai iertător la generarea aleatorie |
| Mesaje între oameni (chat) | **Protocolul Signal** (sau **Noise Protocol Framework** pentru aplicații proprii) | Criptare cap-la-cap, chei efemere, *forward secrecy* și recuperare după compromitere; nu inventa protocolul tău de mesagerie |
| Semnezi digital (cod, documente, mesaje) | **Ed25519** | Semnături mici (64 octeți), rapide, fără parametrul `k` care a distrus chei ECDSA la reutilizare |
| Stabilești o cheie comună cu cineva | **X25519** (ECDH pe Curve25519); hibrid cu **ML-KEM/Kyber** pentru secrete de lungă durată | Rapid, chei mici, greu de folosit greșit; varianta hibridă apără de „recoltează acum, decriptează mai târziu" |
| Verifici integritatea unui fișier (amprentă) | **SHA-256** sau **BLAKE3** | Hash-uri rapide și sigure; BLAKE3 e mai rapid și paralel, SHA-256 e peste tot |
| Autentifici mesaje cu o cheie comună (MAC) | **HMAC-SHA-256** sau **Poly1305** (prin AEAD) | MAC = *Message Authentication Code*, cod de autentificare a mesajului; nu folosi hash simplu cu cheie lipită |
| Derivi chei dintr-un secret principal | **HKDF** (cu SHA-256) | HKDF = *HMAC-based Key Derivation Function*, funcție de derivare a cheilor bazată pe HMAC; o cheie separată pentru fiecare scop |
| Generezi numere aleatorii pentru chei | **CSPRNG**-ul sistemului de operare (`secrets` în Python, `crypto/rand` în Go) | CSPRNG = *Cryptographically Secure Pseudo-Random Number Generator*, generator pseudo-aleatoriu sigur criptografic; niciodată `random` obișnuit |

Dacă nevoia ta nu e în tabel, probabil e o combinație a rândurilor de mai sus,
învelită într-un protocol existent (TLS pentru transport, Signal/Noise pentru
mesagerie, age pentru fișiere). Dacă te trezești că ai nevoie de un algoritm
care nu e în tabel, întreabă-te de două ori de ce.

### Ce NU mai alegi, și de ce

- **MD5, SHA-1** pentru securitate: coliziunile sunt practice. Rămân doar ca
  sume de control necriptografice, și nici acolo nu merită.
- **DES, 3DES, RC4**: chei prea mici sau părtiniri statistice; sparte sau
  interzise în standardele moderne.
- **AES-ECB**: arată tiparul datelor (pinguinul din capitolul 06).
- **AES-CBC fără MAC**: deschide ușa pentru padding oracle.
- **RSA cu umplutură PKCS#1 v1.5** pentru criptare: atacul Bleichenbacher (1998)
  încă mușcă implementări neglijente. Dacă trebuie RSA, folosește OAEP
  (*Optimal Asymmetric Encryption Padding*, umplutură asimetrică optimă) la
  criptare și PSS (*Probabilistic Signature Scheme*) la semnare — dar pentru
  proiecte noi, X25519 + Ed25519 sunt alegeri mai simple și mai sigure.
- **Hash rapid pentru parole** (SHA-256 simplu): miliarde de încercări pe secundă.
- **Orice algoritm „inventat de mine, e secret, deci e sigur"**: vezi secțiunea
  următoare.

---

## 2. Nu-ți inventa propria criptografie

**Analogie.** Poți construi o casă de copac singur. Nu-ți construiești singur
liftul dintr-un bloc de 20 de etaje, chiar dacă înțelegi principiul scripeților.
Nu pentru că ești prost, ci pentru că lifturile sigure sunt rezultatul a
decenii de accidente studiate, standarde și inspecții.

**Cum merge, pe bune.** Regula „*never roll your own crypto*" (nu-ți rula
propria criptografie) nu înseamnă „nu învăța cum funcționează". Înseamnă: în
producție, nu folosi primitive, protocoale sau implementări inventate de tine.
Motivele sunt concrete:

1. **Securitatea nu se vede la testare.** Un cifru inventat „merge" perfect:
   criptează, decriptează, pare aleatoriu. Slăbiciunile (părtiniri statistice,
   relații liniare, scurgeri prin timp) nu apar în testele tale; apar în
   analiza unui criptanalist. Algoritmii standard au supraviețuit ani de
   atacuri publice ale celor mai buni oameni din domeniu.
2. **Principiul lui Kerckhoffs**: sistemul trebuie să rămână sigur chiar dacă
   atacatorul știe totul despre el, mai puțin cheia. „Algoritmul meu e secret"
   nu e o apărare — codul se scurge, se dezasamblează, se ghicește. Istoria e
   plină de cifruri „secrete" sparte imediat ce au fost văzute (de exemplu
   criptarea DVD-urilor, CSS, spartă în 1999).
3. **Detaliile mici ucid.** Nonce reutilizat, comparație în timp variabil,
   erori diferite, cheie derivată fără salt, aleatoriu previzibil — capitolul
   06 e o listă de sisteme cu matematică bună și detalii fatale. Bibliotecile
   mature au aceste detalii rezolvate și testate.
4. **Canalele laterale (side channels)** cer implementări în timp constant,
   fără accesuri la memorie dependente de secrete. Asta e o meserie separată
   de a scrie algoritmul corect pe hârtie.
5. **Nu ai cum să știi ce nu știi.** Atacurile de tip padding oracle, timing
   sau downgrade nu sunt evidente din specificație; sunt lecții învățate din
   incidente reale, deja încorporate în protocoalele moderne (TLS 1.3, Signal,
   Noise).

Ce **poți** și e bine să faci: învață primitivele, implementează-le pentru
exercițiu (ca în exemplele acestui repo), citește specificații, participă la
CTF-uri (*Capture The Flag*, competiții de securitate). Apoi, în produsul real,
cheamă biblioteca.

---

## 3. Biblioteci și unelte recomandate

### libsodium

**Analogie.** O trusă de unelte sigilată, în care fiecare unealtă are un singur
buton și nu te lasă s-o ții invers.

libsodium e biblioteca de referință pentru criptografie aplicată: API
(*Application Programming Interface*, interfață de programare) simplu, cu
alegeri sigure implicite — XChaCha20-Poly1305 pentru criptare autentificată,
Argon2id pentru parole, Ed25519 pentru semnături, X25519 pentru schimb de
chei, generare sigură de aleatoriu, comparații în timp constant, ștergerea
memoriei sensibile. Există legături (*bindings*) pentru aproape orice limbaj.
Dacă nu știi ce bibliotecă să alegi, alege libsodium.

### age — criptare de fișiere pentru oameni

**Analogie.** PGP era un seif cu 40 de butoane și un manual de 300 de pagini.
age e același seif cu o singură cheie și o singură instrucțiune lipită pe ușă.

**age** (de la „actually good encryption") e o unealtă modernă de criptare a
fișierelor, creată de Filippo Valsorda ca alternativă simplă la GPG/PGP.
Chei scurte, format de fișier curat, criptare cu cheie publică X25519 sau cu
parolă (scrypt), fără opțiuni periculoase de configurat. Pentru „criptează
fișierul ăsta pentru X" sau backup-uri criptate, age e alegerea practică.
GPG rămâne relevant unde ecosistemul îl cere (semnarea pachetelor Linux,
chei existente), dar pentru proiecte noi, simplitatea lui age câștigă.

### Altele, pe scurt

- **TLS**: folosește biblioteca limbajului/platformei (OpenSSL, BoringSSL,
  `crypto/tls` din Go, rustls). Nu implementa TLS singur, niciodată.
- **Mesagerie**: biblioteca Signal (libsignal) sau implementări Noise pentru
  protocoale proprii de tip client–server.
- **Parole**: funcția Argon2id din libsodium sau din biblioteca standard a
  ecosistemului tău.
- **Gestionarea secretelor în aplicații**: un manager de secrete dedicat
  (variabile de mediu protejate, Vault, managerul cloud-ului), nu fișiere
  comise în git.

---

## 4. Gestionarea cheilor — partea unde se pierde războiul

**Analogie.** Cea mai bună încuietoare din lume nu ajută dacă lași cheia sub
covoraș, o copie la vecinul certat cu tine și niciuna la tine când te încui
afară. Cheile criptografice sunt la fel: algoritmul e încuietoarea,
gestionarea cheilor e viața reală din jurul ei.

### Principii

- **O cheie, un scop.** Cheia de criptare nu semnează, cheia de semnare nu
  decriptează. Din secretul principal derivi subchei separate cu HKDF, cu
  etichete diferite („criptare-fișiere", „autentificare-mesaje").
- **Chei generate aleatoriu, cu CSPRNG.** Niciodată parole transformate direct
  în chei fără KDF (*Key Derivation Function*, funcție de derivare a cheilor)
  lent și salt.
- **Cheile private nu pleacă de pe dispozitiv** și nu ajung în log-uri, în
  mesaje de eroare, în capturi de ecran sau în repo-uri. Un secret comis în
  git trebuie considerat public pentru totdeauna, chiar dacă îl ștergi din
  istoricul ulterior — rotește-l.
- **Cel mai mic privilegiu**: fiecare serviciu primește doar cheile de care are
  nevoie, pentru cât timp are nevoie.
- **Separă mediile**: cheile de dezvoltare/test nu sunt cheile de producție.

### Backup-ul cheilor

- **Regula 3-2-1**, adaptată: cel puțin 3 copii ale materialului critic, pe
  2 tipuri diferite de suport, 1 în afara locației principale.
- Backup-ul cheii trebuie el însuși protejat: criptat cu o parolă puternică
  sau păstrat offline (hârtie într-un seif, dispozitiv hardware). O cheie de
  backup în clar, în cloud, anulează criptarea.
- **Testează restaurarea.** Un backup netestat e o speranță, nu un backup.
  Restaurează periodic pe un mediu curat și verifică că datele se deschid.
- Pentru utilizatori finali, oferă recuperare gândită din start: frază de
  recuperare, contacte de încredere, partajare a secretului (Shamir) între
  mai multe persoane/dispozitive. Recuperarea improvizată după pierdere e,
  de obicei, o gaură de securitate.

### Rotirea cheilor

Rotirea înseamnă înlocuirea periodică sau la incident a cheilor, astfel încât
o cheie compromisă să aibă o fereastră de expunere limitată:

- **Periodic**, după un calendar proporțional cu riscul (de exemplu anual
  pentru chei de semnare, mai des pentru chei de sesiune — acestea se rotesc
  automat, la fiecare sesiune, prin *forward secrecy*).
- **La evenimente**: plecarea unui angajat cu acces, suspiciune de compromitere,
  schimbarea dispozitivului, descoperirea unei reutilizări de nonce.
- **Mecanism**: fiecare mesaj/fișier poartă un identificator al cheii folosite
  (*key ID*), ca decriptarea să știe ce cheie să încerce; cheile vechi rămân
  doar pentru decriptare o perioadă, apoi se distrug.
- Rotirea nu repară trecutul: datele deja copiate de atacator, criptate cu
  cheia veche compromisă, rămân compromise. De aceea *forward secrecy* (chei
  efemere de sesiune, șterse după folosire) e atât de valoroasă.

### Dacă pierzi cheia

Adevărul incomod, spus din start: **în criptografia adevărată nu există
„am uitat parola, resetează-mi contul" fără o poartă din spate** — iar o poartă
din spate pentru tine e o poartă din spate și pentru atacator. Dacă cheia e
pierdută și nu există backup:

- Datele criptate cu ea sunt, practic, pierdute. Nu există un serviciu care să
  le „spargă" pentru tine; dacă ar exista, criptarea n-ar valora nimic.
- Ce poți face: verifică toate locurile de backup (manager de parole, hârtie,
  alt dispozitiv, exporturi vechi), încearcă parolele vechi plauzibile, caută
  copii necriptate ale datelor.
- Pentru viitor: backup testat, frază de recuperare scrisă offline, eventual
  partajarea secretului între persoane de încredere.
- Dacă cheia e **furată** (nu pierdută): trateaz-o ca compromisă — rotește tot
  ce depinde de ea, revocă certificatele, anunță părțile afectate, schimbă
  parolele protejate de ea.

Proiectează produsul presupunând că pierderea se va întâmpla: avertizează
utilizatorul **înainte**, în limbaj clar, și dă-i un drum de backup simplu,
nu o notă de subsol.

---

## 5. Checklist înainte de lansare

Parcurge lista înainte să pui criptografie în fața utilizatorilor reali.
Dacă un punct e „nu știu", răspunsul e „nu lansa încă".

**Algoritmi și bibliotecă**

- [ ] Folosesc doar algoritmi standard din tabelul de decizie; nimic inventat.
- [ ] Biblioteca e matură, întreținută și actualizată (libsodium / platforma).
- [ ] Criptarea e autentificată (AEAD); nu există CBC fără MAC, nu există ECB.
- [ ] Parolele sunt stocate cu Argon2id + salt unic; nu există hash rapid.
- [ ] Aleatoriul vine din CSPRNG-ul sistemului; nu există `random`/`Math.random`
      pentru chei, token-uri sau nonce-uri.

**Chei și nonce-uri**

- [ ] Nonce-urile sunt unice per cheie, garantat de construcție (contor
      persistent sau nonce mare aleatoriu, XChaCha20).
- [ ] Cheile sunt separate pe scopuri (HKDF cu etichete) și pe medii.
- [ ] Niciun secret nu e în cod, în git, în log-uri sau în mesaje de eroare.
- [ ] Există backup de chei, protejat și **testat prin restaurare**.
- [ ] Există un plan de rotire și de revocare, cu identificatori de cheie în format.

**Protocol și transport**

- [ ] Transportul e TLS modern (1.2+, preferabil 1.3), cu verificare de
      certificat activă și HSTS pe server.
- [ ] Nu există variante vechi acceptate „pentru compatibilitate" (downgrade).
- [ ] Mesajele au protecție anti-replay (nonce/secvență/marcaj temporal).
- [ ] Identitatea celeilalte părți e autentificată, nu doar canalul criptat
      (anti-MITM).

**Erori și canale laterale**

- [ ] Erorile de decriptare/autentificare sunt generice și identice pentru
      orice eșec (fără padding oracle).
- [ ] Comparările de secrete sunt în timp constant (funcțiile bibliotecii).
- [ ] Nu există diferențe de timp sau de răspuns care să depindă de secrete.

**Oameni și operare**

- [ ] Utilizatorul e avertizat clar ce se întâmplă dacă pierde cheia/parola.
- [ ] Există recuperare gândită din start sau asumarea explicită că nu există.
- [ ] Autentificarea în doi pași / passkeys sunt disponibile pentru conturi.
- [ ] Actualizările de securitate ale bibliotecilor sunt monitorizate și aplicate.
- [ ] Cineva din echipă știe ce face la incident: rotire, revocare, anunțare.

---

## Rezumatul capitolului

1. Alege din lista scurtă: Argon2id, AES-GCM/XChaCha20-Poly1305, Signal/Noise,
   Ed25519, X25519 (hibrid cu ML-KEM pentru durată lungă), SHA-256/BLAKE3,
   HMAC/Poly1305.
2. Nu inventa criptografie pentru producție; învață pe exemple, livrează cu
   biblioteci mature (libsodium, age, TLS-ul platformei).
3. Cheile sunt produsul: generare sigură, separare pe scopuri, backup testat,
   rotire planificată, pierdere asumată și comunicată din start.
4. Parcurge checklist-ul înainte de lansare; fiecare punct e o lecție plătită
   de altcineva, în incidente reale.

## Exercițiu final

1. Trebuie să stochezi parolele utilizatorilor unei aplicații noi și, separat,
   să criptezi fișierele lor de backup cu o parolă aleasă de ei. Ce alegi în
   fiecare caz și de ce nu e aceeași construcție?
2. Un coleg propune: „am inventat un cifru mai rapid, algoritmul e secret,
   deci e mai sigur". Răspunde-i cu trei argumente concrete, fără să-l
   insulți, și propune alternativa.
3. Aplicația ta criptează mesaje cu X25519 + AES-GCM, dar datele trebuie să
   rămână secrete 20 de ani. Ce schimbi, ce păstrezi și de ce?
4. Scrie planul de chei pentru o aplicație mică de note criptate: generare,
   separare pe scopuri, backup, rotire, ce se întâmplă la pierderea parolei.
   Maxim o pagină.
5. Ia checklist-ul din capitol și aplică-l pe un proiect propriu sau pe un
   serviciu pe care îl folosești. Notează trei puncte la care răspunsul e
   „nu" sau „nu știu" și ce ai face pentru fiecare.
