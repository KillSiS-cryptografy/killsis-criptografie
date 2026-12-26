# Soluții

Soluțiile exercițiilor din [`exercitii.md`](exercitii.md), cu aceeași numerotare.
Fiecare soluție explică și **de ce**, nu doar răspunsul: în criptografie,
raționamentul e partea care se transferă la probleme noi.

Prescurtări folosite aici: MITM = *man-in-the-middle* („omul din mijloc");
NIST = *National Institute of Standards and Technology* (Institutul Național
de Standarde și Tehnologie din SUA); ML-KEM = *Module-Lattice-Based
Key-Encapsulation Mechanism* (Kyber); ML-DSA = *Module-Lattice-Based Digital
Signature Algorithm* (Dilithium); algoritmul Shor și algoritmul Grover sunt
algoritmii cuantici din capitolul 06; *side channel* = canal lateral de
scurgere a informației; *timing attack* = atac prin măsurarea timpului;
*padding oracle* = oracol de umplutură; *replay* = reluarea unui mesaj vechi;
*downgrade* = retrogradarea forțată la o variantă mai slabă a protocolului.

---

## Capitolul 00 — Introducere

**00.1** Base64 e codificare, nu criptare: e o traducere dintr-un alfabet în
altul, fără cheie, pe care oricine o poate inversa — ca și cum ai scrie parola
cu litere grecești și ai crede că e secretă. Cine obține baza de date o
decodifică instantaneu. Pentru stocarea parolelor pe server nu criptezi deloc:
stochezi un hash lent, cu salt unic (Argon2id), astfel încât nici măcar tu să
nu poți recupera parola originală, dar să poți verifica o încercare de
autentificare.

**00.2** (a) Confidențialitate: informația ajunge la cine nu trebuie.
(b) Integritate: datele au fost modificate fără detectare — de aceea există
MAC-uri și semnături. (c) Disponibilitate: serviciul nu mai poate fi folosit
de utilizatorii legitimi. Criptografia ajută mai ales la primele două; pentru
disponibilitate ai nevoie de infrastructură, redundanță și filtrare.

**00.3** Două motive, dintre mai multe: (1) algoritmul secret se scurge —
codul ajunge la utilizatori, se dezasamblează, un angajat pleacă; în momentul
în care e cunoscut, toată securitatea dispare deodată, spre deosebire de o
cheie, care se poate schimba. (2) Un algoritm nepublic nu a fost atacat de
nimeni competent: slăbiciunile lui sunt necunoscute ție, dar vor fi găsite de
primul atacator motivat. Algoritmii standard (AES, ChaCha20) sunt publici de
decenii și au supraviețuit atacurilor celor mai buni criptanaliști — asta e
dovada de securitate, nu secretul.

**00.4** Ai demonstrat că Base64 se inversează fără cheie, de către oricine,
instantaneu. Deci nu oferă nicio confidențialitate: e doar o reprezentare
text a datelor, utilă pentru transport, inutilă pentru protecție.

## Capitolul 01 — Hash: amprenta datelor

**01.1** O funcție hash e proiectată să fie cu sens unic (*preimage resistant*):
dat hash-ul, găsirea unui mesaj care îl produce trebuie să fie practic
imposibilă, altfel decât încercând mesaje candidate. Nu există „cheie" și nu
există operație inversă. Pentru parole e exact ce vrei: serverul verifică
parola primită calculându-i hash-ul și comparându-l, dar o scurgere a bazei de
date nu dezvăluie parolele direct — atacatorul e forțat să ghicească și să
testeze candidate, iar funcția lentă (Argon2id) face testarea scumpă.

**01.2** Coliziunea nu cere lovirea unei ținte anume, ci oricare două mesaje
care dau același hash. Cu `k` mesaje hash-uite ai aproximativ `k²/2` perechi,
deci șansa de coliziune crește pătratic — ca la paradoxul zilei de naștere, unde
23 de oameni ajung pentru o probabilitate de ~50% de zi comună, deși sunt 365
de zile. Pentru un hash de `n` biți, coliziunea apare după ~2^(n/2) încercări:
la 128 de biți, ~2^64. De aceea hash-urile de securitate au 256 de biți:
coliziunea cere ~2^128 de muncă.

**01.3** Fiecare parolă e hash-uită împreună cu un **salt**: o valoare aleatorie
unică per utilizator, stocată lângă hash. Aceeași parolă + salt diferit = hash
diferit. La o scurgere, atacatorul nu mai poate folosi tabele precalculate
(*rainbow tables*) și nu poate testa o parolă candidată o singură dată pentru
toate conturile: trebuie s-o testeze separat pentru fiecare salt. Bonus: nu se
mai vede din baza de date cine are aceeași parolă cu altcineva.

**01.4** Efectul de avalanșă: schimbarea unei singure litere schimbă, în medie,
jumătate din biții hash-ului, deci aproape toate caracterele hexazecimale par
diferite, fără niciun tipar vizibil. La HMAC, modificarea unui octet face
verificarea să eșueze: eticheta nu se mai potrivește. Un hash simplu nu ar
ajunge pentru autentificare, pentru că oricine poate calcula hash-ul mesajului
modificat și îl poate înlocui pe cel vechi — nu există secret. HMAC folosește o
cheie secretă, deci doar cine o cunoaște poate produce o etichetă validă.

## Capitolul 02 — Criptare simetrică

**02.1** Ascunderea conținutului (confidențialitate) nu oprește modificarea lui:
fără autentificare, atacatorul poate schimba biți în ciphertext și obține, la
decriptare, un text clar modificat previzibil sau poate exploata erorile
(padding oracle). AEAD adaugă o etichetă de autentificare: orice modificare
face decriptarea să eșueze complet și zgomotos, înainte de a produce vreun text
clar. Asta previne, între altele, padding oracle, tăierea și rearanjarea
blocurilor și falsificarea mesajelor.

**02.2** Îi arăți pinguinul ECB: o imagine criptată cu AES-ECB în care conturul
rămâne perfect vizibil, pentru că blocuri clare identice produc blocuri
criptate identice. „E AES" nu spune nimic despre modul de folosire; ECB scurge
tiparul datelor și permite rearanjarea blocurilor. Recomandarea: un mod
autentificat cu nonce unic — AES-256-GCM sau XChaCha20-Poly1305, prin
libsodium sau biblioteca platformei.

**02.3** În GCM, fluxul pseudo-aleatoriu folosit la criptare e determinat de
perechea (cheie, nonce). Aceeași pereche = același flux pentru ambele mesaje.
XOR-ul celor două ciphertext-uri anulează fluxul și lasă XOR-ul textelor clare,
din care mesajele se recuperează cu statistică de limbă. Mai rău, reutilizarea
dezvăluie subcheia de autentificare, deci atacatorul poate falsifica mesaje
valide. Nonce-ul nu trebuie să fie secret, dar trebuie să fie **unic** per cheie.

**02.4** În ambele exemple, modificarea unui octet din ciphertext face
decriptarea să eșueze cu o eroare de autentificare și nu produce niciun text
clar parțial — exact comportamentul AEAD. În imaginea ECB, zonele uniforme
(fundalul, corpul pinguinului) rămân recunoscibile ca tipar, deși fiecare bloc
e criptat; cu un mod corect (GCM/ChaCha20-Poly1305), imaginea criptată arată ca
zgomot uniform, fără contururi.

## Capitolul 03 — Criptare asimetrică

**03.1** Criptarea pentru cineva: folosești cheia **publică** a destinatarului
(fanta cutiei poștale — oricine poate arunca o scrisoare), iar doar el, cu
cheia privată, poate deschide. Semnarea: folosești cheia **privată** a ta
(ștampila personală), iar oricine, cu cheia ta publică, poate verifica faptul
că semnătura e autentică și mesajul nemodificat. Criptarea dă
confidențialitate; semnătura dă autenticitate și integritate, nu ascunde
mesajul.

**03.2** RSA e lent și poate cripta direct doar mesaje mai mici decât cheia.
Criptarea hibridă: generezi o cheie simetrică aleatorie de sesiune, criptezi
fișierul cu ea (AES-GCM/XChaCha20-Poly1305 — rapid, autentificat), apoi
criptezi doar cheia de sesiune, mică, cu cheia publică a destinatarului (sau o
stabilești prin X25519). Trimiți ambele părți. Destinatarul decriptează cheia
de sesiune cu cheia privată, apoi fișierul cu cheia de sesiune. Așa funcționează
TLS, PGP, age și aproape tot ce criptează date reale.

**03.3** Ar putea fi un MITM: atacatorul prezintă un certificat pentru alt
domeniu (sau emis de o autoritate nerecunoscută) și stă între tine și site,
citind și modificând traficul, în timp ce conexiunea pare „criptată".
Avertismentul browserului **este** mecanismul de apărare: verificarea
certificatului leagă cheia de identitatea site-ului. „Continuă oricum" înseamnă
că accepți o cheie neautentificată — criptare perfectă, dar către atacator.

**03.4** La RSA: pereche de chei (publică pentru criptare/verificare, privată
secretă pentru decriptare/semnare). La X25519: fiecare parte generează o cheie
privată și publică efemeră, schimbă cheile publice și ajunge, independent, la
același secret comun, fără ca secretul să călătorească vreodată. La Ed25519:
cheia privată semnează, cheia publică verifică. Modificarea unui octet după
semnare face verificarea să eșueze: semnătura acoperă mesajul exact, deci orice
schimbare o invalidează.

## Capitolul 04 — Schimb de chei și protocoale

**04.1** Fără autentificare, MITM-ul face două schimburi Diffie–Hellman separate:
unul cu Alice (pretinzând că e Bob) și unul cu Bob (pretinzând că e Alice).
Fiecare stabilește o cheie comună cu atacatorul, care decriptează, citește,
modifică și recriptează fiecare mesaj. Lipsește autentificarea identității:
semnarea cheilor efemere cu chei de identitate pe termen lung (ca în Signal și
TLS) sau verificarea amprentelor pe un canal separat.

**04.2** *Forward secrecy* înseamnă că compromiterea cheii de identitate de azi
nu decriptează traficul de ieri. Mecanismul: fiecare sesiune (sau mesaj, în
Double Ratchet) folosește chei efemere Diffie–Hellman, șterse după folosire.
Atacatorul care înregistrează traficul și fură mai târziu cheia privată pe
termen lung nu poate reconstrui cheile de sesiune șterse, deci înregistrările
rămân ilizibile.

**04.3** Pentru că o cheie compromisă sau folosită greșit într-un scop nu
trebuie să compromită celelalte scopuri. Scenariu: aceeași cheie criptează
mesaje și autentifică token-uri de sesiune; o scurgere printr-un canal lateral
(side channel) sau o greșeală de implementare în verificarea token-urilor
expune cheia care decriptează tot istoricul. Cu HKDF și etichete diferite
(„criptare", „autentificare"), fiecare subcheie e independentă: paguba rămâne
limitată la scopul ei, iar rotirea se poate face separat.

**04.4** La Diffie–Hellman de jucărie, ambele părți combină cheia privată proprie
cu cheia publică a celeilalte și obțin același secret, deși pe canal au circulat
doar valori publice — un observator nu poate calcula secretul din ele (în
varianta reală, din cauza dificultății logaritmului discret). La HKDF, etichete
diferite dau chei complet diferite și fără relație vizibilă; schimbarea unui
singur caracter din etichetă produce o cheie cu totul alta — exact separarea pe
scopuri dorită.

## Capitolul 05 — Parole și aleatoriu

**05.1** SHA-256 e proiectat să fie **rapid**: o placă video calculează miliarde
de hash-uri pe secundă, deci un atac cu dicționar asupra unei baze de date
scurse încearcă miliarde de parole candidate pe secundă. Pentru stocarea
parolelor vrei opusul vitezei: o funcție lentă și consumatoare de memorie, cu
salt unic, care face fiecare încercare scumpă pentru atacator, dar rămâne
acceptabilă (zeci/sute de milisecunde) la autentificarea legitimă. Algoritmul:
Argon2id (alternative acceptabile: bcrypt, scrypt).

**05.2** Fraza-parolă din 5 cuvinte aleatorii câștigă detașat. `Mihai2020!` e
construită din piese previzibile (nume + an + semn de exclamare) pe care
atacurile cu dicționar și reguli de variație le încearcă devreme. Cinci cuvinte
alese aleatoriu dintr-un dicționar de câteva mii dau un spațiu de căutare de
ordinul zecilor de biți de entropie reali, deși fraza e mai ușor de ținut minte.
Contează entropia — imprevizibilitatea reală — nu prezența simbolurilor.

**05.3** Generatoarele obișnuite (`random`, `Math.random`) sunt PRNG-uri
deterministe, proiectate pentru simulări și jocuri: starea lor internă se poate
reconstrui din câteva ieșiri observate, deci valorile viitoare devin
previzibile — fatal pentru chei și token-uri. Folosești CSPRNG-ul sistemului de
operare, prin interfața limbajului (`secrets` în Python, `crypto/rand` în Go,
`crypto.getRandomValues` în browser), ale cărui ieșiri rămân imprevizibile chiar
după observarea multor valori anterioare.

**05.4** Verificarea PBKDF2 durează intenționat (zeci–sute de milisecunde, în
funcție de numărul de iterații), deci un atacator poate încerca doar câteva
mii/zeci de mii de candidate pe secundă per nucleu, față de miliarde la un hash
rapid — diferența dintre „spart azi" și „nu merită economic". Token-urile
generate sigur nu se repetă și nu arată niciun tipar: fiecare e independent și
imprevizibil, cum trebuie să fie materialul criptografic.

## Capitolul 06 — Atacuri și greșeli

**06.1** La 10^9 încercări/secundă: 2^56 ≈ 7,2 × 10^16, deci ~7,2 × 10^7 secunde
≈ 2,3 ani în cel mai rău caz (jumătate, în medie) — iar mașinile specializate
fac mult mai mult de un miliard pe secundă, deci DES e mort. Pentru 2^128 ≈
3,4 × 10^38, timpul e ~10^22 de ani: nu există buget, energie sau răbdare pentru
așa ceva. Fiecare bit în plus **dublează** spațiul cheilor: 128 de biți nu e „de
două ori mai greu" decât 64, e de 2^64 de ori mai greu. Creșterea e exponențială,
de aceea lungimea cheii e o apărare atât de eficientă.

**06.2** Atacul e **padding oracle**: răspunsurile diferite trădează dacă
umplutura PKCS#7 a mesajului decriptat e validă, iar atacatorul modifică
octeții blocului anterior, octet cu octet, până când umplutura „iese" — din
răspunsurile da/nu reconstruiește textul clar, fără cheie, cu ~128 de cereri per
octet. Proiectarea corectă: criptare autentificată (AEAD, de exemplu
AES-GCM/XChaCha20-Poly1305), astfel încât mesajul modificat e respins întreg;
dacă CBC e impus, autentifică înainte de decriptare (*encrypt-then-MAC*, chei
separate) și întoarce aceeași eroare generică, în timp constant, pentru orice
eșec.

**06.3** Algoritmul Shor rezolvă factorizarea și logaritmul discret, deci sparge
complet RSA, DH, ECDH/X25519 și semnăturile ECDSA/Ed25519 pe un calculator
cuantic mare și corectat de erori. Răspunsul practic: algoritmi post-cuantici
standardizați de NIST — ML-KEM (Kyber) pentru stabilirea cheilor și ML-DSA
(Dilithium) pentru semnături — folosiți de obicei hibrid, împreună cu X25519.
Algoritmul Grover accelerează doar căutarea prin forță brută, înjumătățind
securitatea efectivă în biți a criptografiei simetrice: AES-128 ajunge la ~64
de biți, AES-256 rămâne la ~128, deci răspunsul e chei de 256 de biți, nu alt
algoritm. *Harvest now, decrypt later*: atacatorii înregistrează azi trafic
criptat cu RSA/ECDH ca să-l decripteze când mașinile cuantice vor exista; de
aceea secretele cu durată lungă de viață au nevoie de protecție post-cuantică
**acum**, nu atunci.

**06.4** În GCM, ciphertext = text clar XOR flux pseudo-aleatoriu determinat de
(cheie, nonce). Cu același flux pentru două mesaje, C1 XOR C2 = P1 XOR P2:
fluxul se anulează, iar din XOR-ul textelor clare, cu spații și litere
frecvente cunoscute, ambele mesaje se descurcă. Timing attack-ul măsoară cât
durează comparația unui secret: comparația obișnuită se oprește la primul octet
greșit, deci timpul trădează câți octeți inițiali au fost corecți, iar
secretul se recuperează octet cu octet, statistic, din milioane de cereri.
Comparația în timp constant parcurge întotdeauna toți octeții, deci timpul nu
mai depinde de secret. Exemple de replay/downgrade: o comandă semnată „deschide
ușa", capturată și retrimisă a doua zi (apărare: nonce unic, număr de secvență,
marcaj temporal scurt); un MITM care șterge algoritmii puternici din negocierea
TLS și lasă doar unul vechi, spart (apărare: negociere autentificată, ca în
TLS 1.3, și dezactivarea variantelor vechi).

## Capitolul 07 — Cum alegi în practică

**07.1** Parole stocate → Argon2id cu salt unic (lent, scump de ghicit offline).
Fișiere criptate → AES-256-GCM sau XChaCha20-Poly1305 (AEAD: confidențialitate
plus detectarea modificărilor; XChaCha20 are nonce mare). Mesaje între oameni →
protocolul Signal (sau Noise pentru aplicații proprii): E2E, forward secrecy,
recuperare după compromitere. Semnături → Ed25519 (mici, rapide, fără capcana
`k`). Schimb de chei → X25519, hibrid cu ML-KEM/Kyber pentru secrete de lungă
durată. Integritate de fișier → SHA-256 sau BLAKE3. MAC → HMAC-SHA-256 sau
Poly1305 (prin AEAD). Bonus: derivare de chei → HKDF; aleatoriu → CSPRNG-ul
sistemului.

**07.2** Trei argumente: (1) Viteza nu e securitate — un cifru rapid și slab e
doar o modalitate rapidă de a pierde date; AES și ChaCha20 sunt deja rapide,
inclusiv cu accelerare hardware. (2) Algoritmul secret încalcă principiul lui
Kerckhoffs: codul se scurge sau se dezasamblează, iar atunci securitatea
dispare complet și nu poți schimba algoritmul ca pe o cheie. (3) Nimeni
competent nu l-a atacat: slăbiciunile (părtiniri, canale laterale de tip side
channel/timing, greșeli de implementare) sunt necunoscute ție și vor fi găsite
de atacator. Alternativa: libsodium cu XChaCha20-Poly1305 sau AES-256-GCM din
biblioteca platformei — testate, în timp constant, întreținute.

**07.3** Îi spui adevărul, clar și fără ocolișuri: fără parolă, cheie sau backup,
datele criptate corect nu pot fi recuperate — nu există poartă din spate, iar
dacă ar exista pentru el, ar exista și pentru atacator. Opțiunile reale:
căutarea oricărui backup (manager de parole, hârtie, alt dispozitiv), încercarea
parolelor vechi plauzibile, copii necriptate ale datelor. Din start ar fi
trebuit proiectate: backup de cheie protejat și testat prin restaurare, frază
de recuperare scrisă offline, avertisment explicit înainte de activarea
criptării și, eventual, partajarea secretului între persoane de încredere.

**07.4** Răspunsul depinde de proiect, dar o soluție bună numește puncte
concrete din checklist (de exemplu: parole stocate cu hash rapid; nonce generat
aleatoriu de 96 de biți la volum mare cu AES-GCM; secrete în repo; erori de
decriptare diferite; fără backup de chei testat), riscul fiecăruia (atac cu
dicționar offline, coliziune de nonce și falsificare, compromitere totală la
scurgerea repo-ului, padding oracle, pierdere definitivă a datelor) și primul
pas de remediere (migrare la Argon2id, trecere la XChaCha20-Poly1305 sau contor
persistent, rotirea secretelor expuse, erori generice în timp constant, backup
criptat plus test de restaurare). Cu `age`, pașii sunt: generezi o pereche de
chei (`age-keygen`), păstrezi cheia privată offline, criptezi pentru cheia
publică a destinatarului (`age -r <cheie-publică> -o fisier.age fisier`) și
verifici decriptarea pe o copie de test înainte să ștergi originalul.
