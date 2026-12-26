# 06 — Atacuri și greșeli celebre

> Regula capitolului: aproape niciodată nu sparge cineva matematica.
> Sparge **felul în care ai folosit-o**: o cheie reutilizată, o parolă slabă,
> un mesaj de eroare prea sincer, un ceas care spune prea mult.
> Fiecare atac de mai jos are aceeași structură: **analogie** (ca pentru un copil
> de 5 ani), **cum merge** (mecanismul real), **cum te aperi**.

Câteva prescurtări pe care le vei întâlni aici, explicate din start:

- **MITM** = *man-in-the-middle*, „omul din mijloc": atacatorul stă între tine și
  cel cu care vorbești și citește sau modifică mesajele fără să știi.
- **NIST** = *National Institute of Standards and Technology*, Institutul Național
  de Standarde și Tehnologie din SUA — instituția care standardizează algoritmii
  folosiți de toată lumea (AES, SHA, noii algoritmi post-cuantici).
- **ML-KEM** = *Module-Lattice-Based Key-Encapsulation Mechanism*, mecanism de
  încapsulare a cheii bazat pe rețele modulare — numele oficial NIST pentru
  algoritmul cunoscut ca **Kyber**.
- **ML-DSA** = *Module-Lattice-Based Digital Signature Algorithm*, algoritm de
  semnătură digitală bazat pe rețele modulare — numele oficial NIST pentru
  algoritmul cunoscut ca **Dilithium**.
- **Algoritmul Shor** și **algoritmul Grover**: doi algoritmi pentru calculatoare
  cuantice, explicați pe larg la finalul capitolului.
- **Side channel** = „canal lateral": informație care se scurge nu prin mesaj,
  ci pe lângă el — timp, consum de curent, sunet, căldură.
- **Timing attack** = atac prin măsurarea timpului: cât durează un răspuns
  trădează ce s-a întâmplat înăuntru.
- **Padding oracle** = „oracol de umplutură": un sistem care răspunde, direct sau
  indirect, dacă umplutura (*padding*) unui mesaj decriptat este corectă sau nu,
  iar atacatorul folosește răspunsurile ca pe un oracol care îi dezvăluie mesajul.
- **Replay** = „reluare": atacatorul înregistrează un mesaj valid și îl retrimite
  mai târziu, ca și cum ar fi nou.
- **Downgrade** = „retrogradare": atacatorul convinge cele două părți să folosească
  o variantă mai veche și mai slabă a protocolului, pe care știe s-o spargă.

---

## 1. Brute force — încerci toate cheile

**Analogie.** Ai un lacăt cu cifru de 3 rotițe. Un hoț răbdător încearcă
000, 001, 002... până la 999. Nu e deștept, e doar răbdător. Dacă lacătul ar
avea 30 de rotițe, hoțul ar îmbătrâni lângă ușă.

**Cum merge.** *Brute force* („forță brută") înseamnă să încerci, pe rând,
fiecare cheie posibilă până când decriptarea produce ceva cu sens.
Numărul total de chei posibile se numește **spațiul cheilor** (*keyspace*).
Pentru o cheie de `n` biți, spațiul are `2^n` chei:

| Lungimea cheii | Număr de chei posibile | Timp la 1 miliard de încercări/secundă |
|---|---|---|
| 40 biți (criptare veche, anii '90) | ~1 bilion (2^40) | ~18 minute |
| 56 biți (DES, *Data Encryption Standard*) | ~72 de cvadrilioane (2^56) | ~2,3 ani pe un singur calculator; mașini specializate l-au spart în ore încă din 1998 |
| 64 biți | 2^64 | ~585 de ani |
| 80 biți | 2^80 | ~38 de milioane de ani |
| 128 biți (AES-128) | 2^128 ≈ 3,4 × 10^38 | ~10^22 de ani — mult peste vârsta Universului (~1,4 × 10^10 ani) |
| 256 biți (AES-256) | 2^256 | absurd; nu există suficientă energie în Univers ca să numeri până acolo |

Două idei importante:

1. **Fiecare bit în plus dublează munca.** De la 56 la 57 de biți nu e „puțin
   mai greu", e de două ori mai greu. De aceea saltul de la 56 la 128 de biți
   nu e o îmbunătățire, e o altă lume.
2. **În medie găsești cheia după jumătate din spațiu.** Tabelul de mai sus e
   cazul cel mai rău; în medie împarți timpul la 2. Nu schimbă concluzia.

Atacul presupune că atacatorul poate recunoaște o decriptare corectă (textul
are sens, sau eticheta de autentificare se potrivește) și că poate încerca
offline, pe calculatoarele lui, fără să fie încetinit de serverul tău.

**Cum te aperi.**

- Folosește chei de cel puțin 128 de biți generate aleatoriu (nu derivate dintr-o
  parolă slabă — vezi atacul următor).
- Dacă cheia vine dintr-o parolă, problema nu mai e spațiul cheilor, ci spațiul
  parolelor, care e mult mai mic. Acolo te apără o funcție lentă de derivare
  (Argon2id), care face fiecare încercare scumpă.

---

## 2. Atacul cu dicționar — parolele oamenilor sunt previzibile

**Analogie.** Hoțul nu mai încearcă toate combinațiile de la lacăt. Încearcă
mai întâi datele de naștere, numele câinelui și „1234", pentru că știe că
oamenii aleg lucruri ușor de ținut minte.

**Cum merge.** Oamenii nu aleg parole aleatorii. Aleg cuvinte, nume, date,
șabloane de tastatură (`qwerty`, `1qaz2wsx`), parole din liste scurse pe
internet de la alte site-uri. Un atac cu dicționar încearcă o listă ordonată
de la cele mai probabile la cele mai puțin probabile, plus variații automate:
`parola` → `Parola`, `parola1`, `parola2024`, `p@rola`. Listele reale au
miliarde de intrări, adunate din scurgeri de date.

Consecința practică: o parolă de 8 caractere „complicată" dar aleasă de om
(`Mihai2020!`) cade în secunde, în timp ce o frază-parolă din 5 cuvinte
aleatorii (`calm-râu-piatră-fereastră-nor`) are un spațiu de căutare enorm,
deși e mai ușor de ținut minte.

Dacă parolele sunt stocate ca hash rapid (de exemplu SHA-256 simplu, fără
salt), atacatorul încearcă miliarde de candidate pe secundă pe o placă video.
De aceea parolele se stochează cu funcții lente și cu salt unic per utilizator
(Argon2id, bcrypt, scrypt).

**Cum te aperi.**

- Parole lungi, unice per site, generate de un manager de parole.
- Dacă stochezi parole: Argon2id cu salt aleatoriu unic. Niciodată hash rapid,
  niciodată criptare reversibilă a parolelor.
- Autentificare în doi pași, ca parola furată să nu fie suficientă.
- Limitează încercările online (încetinire progresivă, blocare temporară),
  dar nu te baza doar pe asta: dacă baza de date scurge, atacul devine offline.

---

## 3. Timing attack — ceasul trădează secretul

**Analogie.** Îi spui unui prieten un cuvânt secret, literă cu literă. El
ghicește: „începe cu A?" Tu răspunzi repede „nu". „Începe cu M?" — te gândești
o fracțiune mai mult, pentru că prima literă chiar e M și verifici și a doua.
Chiar dacă spui tot „nu", timpul tău de gândire l-a trădat.

**Cum merge.** Multe comparații de șiruri (de exemplu `==` în majoritatea
limbajelor) se opresc la primul caracter diferit. Dacă serverul compară un
token, o semnătură sau un MAC (*Message Authentication Code*, cod de
autentificare a mesajului) primit de la atacator cu valoarea corectă folosind
o comparație obișnuită, atunci:

- dacă primul octet e greșit, comparația se termină imediat;
- dacă primul octet e corect și al doilea e greșit, durează un pic mai mult;
- și tot așa.

Diferența e de ordinul nanosecundelor, dar atacatorul poate trimite milioane
de cereri și face statistică: zgomotul rețelei se mediază, semnalul rămâne.
Așa recuperează secretul octet cu octet, fără să-l ghicească vreodată întreg.
Atacul funcționează și prin rețea, demonstrat practic, nu doar în laborator.

**Cum te aperi.** Compară secretele în **timp constant**: parcurgi întotdeauna
toți octeții, acumulezi diferențele cu operații pe biți și răspunzi abia la
final. Bibliotecile serioase oferă funcții gata făcute (de exemplu
`hmac.compare_digest` în Python, `crypto/subtle.ConstantTimeCompare` în Go,
`sodium_memcmp` în libsodium). Vezi exemplul:
[`../exemple/comparare_in_timp_constant.py`](../exemple/comparare_in_timp_constant.py).

Regulă generală: **timpul de răspuns nu trebuie să depindă de secrete.**
Aceeași idee apare la verificarea parolelor, la decriptare și la semnături.

---

## 4. Padding oracle — eroarea prea sinceră

**Analogie.** Trimiți unei mașinării bilete sigilate. Mașinăria nu-ți spune
niciodată ce scrie în bilet, dar îți spune, politicos, două lucruri diferite:
„biletul e rupt" sau „biletul e întreg, dar scrisul nu are sens". Cu destule
bilete modificate puțin câte puțin și cu răspunsurile ei, ajungi să citești
biletul original fără să-l deschizi vreodată.

**Cum merge.** În modul CBC (*Cipher Block Chaining*, înlănțuirea blocurilor
criptate), mesajul e umplut la final cu octeți de *padding* (umplutură) după
regula PKCS#7 (*Public Key Cryptography Standards*, standardele de criptografie
cu cheie publică; regula spune: dacă lipsesc `k` octeți, adaugi `k` octeți,
fiecare cu valoarea `k`). La decriptare, serverul verifică umplutura.

Dacă atacatorul află — dintr-un mesaj de eroare diferit, dintr-un cod de stare
diferit sau chiar din timpul de răspuns — dacă umplutura a fost validă sau nu,
are un **padding oracle**: un oracol care răspunde da/nu la întrebarea „e
umplutura corectă?". Modificând octeții blocului anterior (în CBC, fiecare
bloc decriptat depinde de blocul criptat anterior), atacatorul poate forța,
octet cu octet, valori cunoscute ale umpluturii și deduce textul clar original.
Costul: în jur de 128 de cereri per octet, în medie. Nu e nevoie de cheie.

Atacul a lovit în practică, repetat: ASP.NET (2010), TLS cu CBC (BEAST, Lucky13),
biblioteci JWT (*JSON Web Token*) și multe aplicații web care decriptau cookie-uri
CBC fără autentificare.

**Cum te aperi.**

- Folosește criptare autentificată (AEAD, *Authenticated Encryption with
  Associated Data* — criptare autentificată cu date asociate), de exemplu
  AES-GCM sau ChaCha20-Poly1305: mesajul modificat e respins întreg, înainte de
  orice verificare de umplutură, și nu există oracol.
- Dacă ești blocat pe CBC: autentifică întâi, decriptează după
  (*encrypt-then-MAC*), cu chei separate, și întoarce **aceeași** eroare generică
  pentru orice eșec, în timp constant.
- Nu lăsa niciodată diferențe observabile între „umplutură greșită" și
  „conținut greșit".

---

## 5. Reutilizarea nonce-ului în GCM — dezastrul tăcut

**Analogie.** Ai un caiet de coduri de unică folosință: fiecare pagină se
folosește o singură dată, apoi se aruncă. Dacă, din lene, folosești aceeași
pagină pentru două mesaje, cine le vede pe amândouă poate începe să le
descurce unul din altul.

**Cum merge.** GCM (*Galois/Counter Mode*, modul Galois/contor) criptează în
esență ca un flux: generează un șir pseudo-aleatoriu (*keystream*) din cheie și
din **nonce** (număr folosit o singură dată — *number used once*) și îl
combină cu textul clar prin XOR (*exclusive or*, SAU exclusiv pe biți).

Dacă aceeași pereche (cheie, nonce) criptează două mesaje diferite, șirul
pseudo-aleatoriu e **identic** pentru ambele. Atunci:

```text
C1 XOR C2 = (P1 XOR flux) XOR (P2 XOR flux) = P1 XOR P2
```

Fluxul se anulează. Atacatorul rămâne cu XOR-ul celor două texte clare, din
care, cu puțină statistică a limbii (spațiile și literele frecvente), recuperează
ambele mesaje. Asta e deja grav, dar în GCM e și mai rău: reutilizarea nonce-ului
dezvăluie și cheia de autentificare internă (subcheia de hash GHASH), după care
atacatorul poate **falsifica** mesaje valide, cu etichete de autentificare
corecte, pentru acea cheie. Adică nu doar citește trecutul, ci și scrie viitorul.

Greșeala apare în practică din: nonce-uri generate aleatoriu de 96 de biți
folosite la volum mare (coliziunile devin probabile după ~2^32 de mesaje cu
aceeași cheie), contoare care se resetează la repornire, mașini virtuale clonate
cu aceeași stare, sau nonce fix „temporar" rămas în cod.

Vezi dezastrul reprodus pas cu pas:
[`../exemple/nonce_reutilizat.py`](../exemple/nonce_reutilizat.py).

**Cum te aperi.**

- Nu reutiliza **niciodată** un nonce cu aceeași cheie. Nici „o singură dată",
  nici „doar pentru teste".
- Preferă construcții cu nonce mare, generat aleatoriu în siguranță:
  XChaCha20-Poly1305 are nonce de 192 de biți, unde coliziunea aleatorie e
  practic imposibilă. La AES-GCM (nonce de 96 de biți), folosește contor
  persistent sau limitează drastic numărul de mesaje per cheie și rotește cheia.
- Lasă biblioteca să genereze nonce-ul și salvează-l lângă mesaj (nu e secret).
- Dacă bănuiești reutilizare: rotește cheia imediat; mesajele vechi trebuie
  considerate compromise.

Aceeași familie de greșeală: reutilizarea lui `k` la semnăturile ECDSA
(*Elliptic Curve Digital Signature Algorithm*) — așa au fost furate cheile
private de pe PlayStation 3 în 2010, pentru că Sony folosea același `k` constant.

---

## 6. ECB și pinguinul — tiparul care se vede prin criptare

**Analogie.** Vopsești un desen cu șabloane: fiecare culoare e înlocuită mereu
cu aceeași altă culoare. Desenul e „ascuns", dar contururile se văd perfect,
pentru că zonele identice rămân identice.

**Cum merge.** ECB (*Electronic Codebook*, „cartea de coduri electronică") e cel
mai simplu mod de folosire a unui cifru pe blocuri: fiecare bloc de 16 octeți
e criptat independent, cu aceeași cheie. Consecința: **blocuri clare identice
produc blocuri criptate identice.** Într-o imagine, zonele mari de aceeași
culoare (fundalul alb, corpul negru al pinguinului Tux, mascota Linux) rămân
vizibile ca tipar, deși fiecare bloc e criptat corect. De aici celebra imagine
„ECB penguin".

În date reale, scurgerea e la fel de serioasă: înregistrări repetate într-o
bază de date, sume identice, antete fixe — toate trădează structura, chiar dacă
nu conținutul exact. Iar blocurile pot fi tăiate și rearanjate între mesaje
(*cut-and-paste*), pentru că nimic nu le leagă de poziția lor.

Vezi reproducerea:
[`../exemple/ecb_pinguin.py`](../exemple/ecb_pinguin.py).

**Cum te aperi.** Nu folosi ECB pentru nimic mai lung de un bloc — practic,
nu-l folosi deloc în aplicații. Folosește un mod autentificat cu nonce unic
(AES-GCM, XChaCha20-Poly1305). ECB rămâne util doar ca piesă internă, în
construcția altor algoritmi.

---

## 7. MITM — omul din mijloc

**Analogie.** Tu și prietenul tău vă trimiteți bilețele printr-un coleg.
Colegul citește fiecare bilet, îl copiază, poate schimba cuvinte, și îl dă mai
departe. Amândoi credeți că vorbiți direct. Nu vorbiți.

**Cum merge.** MITM (*man-in-the-middle*) înseamnă că atacatorul se interpune
în canalul de comunicare: primește mesajele tale, le decriptează (sau le
primește în clar), le citește/modifică și le retrimite mai departe, eventual
recriptate către destinație. Criptarea singură nu te apără: dacă criptezi cu o
cheie publică a atacatorului, ai criptat perfect — pentru atacator.

De aceea criptografia modernă leagă criptarea de **autentificarea identității**:
certificatele din TLS (*Transport Layer Security*, securitatea stratului de
transport — protocolul din spatele HTTPS) spun „această cheie chiar aparține
site-ului băncii", semnate de o CA (*Certificate Authority*, autoritate de
certificare). În aplicațiile de mesagerie, „numerele de siguranță" / amprentele
cheilor se compară pe un alt canal, ca să prinzi înlocuirea cheii.

Forme practice: rețele Wi-Fi false cu același nume, servere DNS (*Domain Name
System*, sistemul numelor de domenii) compromise, certificate emise greșit,
proxy-uri instalate pe dispozitiv, avertismente de certificat ignorate de
utilizator („continuă oricum").

**Cum te aperi.**

- Folosește TLS cu verificare corectă a certificatului; nu dezactiva niciodată
  verificarea „ca să meargă".
- Activează HSTS (*HTTP Strict Transport Security*) pe servere, ca browserul să
  refuze varianta necriptată.
- În mesagerie, verifică amprentele cheilor pentru conversațiile sensibile.
- Nu instala certificate rădăcină necunoscute și nu ignora avertismentele de
  certificat — avertismentul **este** apărarea.

---

## 8. Replay — mesajul vechi, trimis din nou

**Analogie.** La poartă spui parola „deschide". Cineva te înregistrează și
mâine redă înregistrarea. Poarta aude parola corectă și se deschide, deși tu
nu ești acolo.

**Cum merge.** Un mesaj poate fi perfect criptat și autentificat, dar dacă nu
e legat de un moment sau de o sesiune anume, atacatorul îl poate captura și
retrimite identic: „transferă 100 de lei", „deschide ușa", „acest token e
valid". Serverul vede un mesaj valid — pentru că este valid, doar că e vechi.
Criptarea protejează conținutul, nu prospețimea.

**Cum te aperi.**

- Include în mesaj un nonce unic sau un număr de secvență crescător, verificat
  de server (respinge duplicatele și valorile vechi).
- Include un marcaj temporal și acceptă doar o fereastră scurtă de timp.
- Leagă mesajul de sesiune: o provocare (*challenge*) aleatorie trimisă de
  server, la care răspunsul trebuie să facă referire.
- Token-urile de unică folosință se invalidează după prima utilizare.

---

## 9. Downgrade — te convinge să vorbești „ca pe vremuri"

**Analogie.** Tu și prietenul tău aveți un limbaj secret nou, greu de spart,
dar îl știți și pe cel vechi din copilărie, ușor. Un străin vă spune fiecăruia:
„celălalt nu mai știe limbajul nou, vorbiți-l pe cel vechi." Ascultați — și
străinul înțelege tot.

**Cum merge.** Protocoalele reale negociază versiunea și algoritmii la începutul
conexiunii, ca să rămână compatibile cu echipamente vechi. Dacă negocierea nu
e autentificată, un MITM poate șterge din ofertă variantele puternice și lăsa
doar una slabă, veche, spartă (export-grade, RC4, DES, SSL 3.0). Ambele părți
cred că cealaltă „doar atât știe". Așa au funcționat atacuri celebre ca FREAK
și Logjam (2015), care forțau criptare slabă din anii '90 în TLS modern.

**Cum te aperi.**

- Autentifică transcrierea negocierii: în TLS 1.3, întregul schimb inițial e
  semnat/autentificat, deci modificarea ofertei e detectată.
- Dezactivează versiunile și algoritmii vechi pe server; nu păstra compatibilitate
  „pentru orice eventualitate".
- Folosește mecanisme de tip *fallback protection* și HSTS, ca revenirea la
  variante slabe să fie refuzată, nu doar descurajată.
- Actualizează bibliotecile: multe atacuri de tip downgrade lovesc implementări
  vechi, nu protocolul curent.

---

## 10. Side channels — secrete care se scurg pe lângă mesaj

**Analogie.** Nu auzi ce spune cineva în camera alăturată, dar auzi cât de tare
bate la tastatură, vezi lumina de sub ușă și simți căldura. Nu e mesajul, dar
afli destule.

**Cum merge.** Un **side channel** (canal lateral) e orice informație fizică sau
de comportament care depinde de secrete:

- **Timp** — timing attack, descris mai sus.
- **Consum de curent și emisii electromagnetice** — un cip care procesează o
  cheie consumă diferit în funcție de biții prelucrați. Cu măsurători repetate
  și statistică (analiză diferențială de putere), cheia se recuperează din
  carduri inteligente și dispozitive încorporate. Apărarea: implementări cu
  consum constant, mascarea valorilor intermediare, zgomot adăugat.
- **Cache** — procesorul păstrează date frecvente într-o memorie rapidă.
  Atacatorul, rulând pe aceeași mașină, măsoară ce zone de cache sunt „calde"
  și deduce ce tabele a accesat implementarea AES, deci informații despre cheie.
  Atacurile de tip Spectre/Meltdown (2018) au arătat că și izolare între procese
  poate fi ocolită prin astfel de scurgeri.
- **Sunet, lumină, erori** — chiar și zgomotul unui procesor sau LED-ul unui
  dispozitiv au fost folosite în demonstrații de laborator.

**Cum te aperi.**

- Folosește implementări scrise să fie rezistente: timp constant, fără accesuri
  la memorie dependente de secrete, fără ramificații dependente de secrete.
  Bibliotecile mature (libsodium, implementările AES cu instrucțiuni hardware
  AES-NI) fac asta pentru tine.
- Nu scrie singur primitive criptografice: corectitudinea matematică e partea
  ușoară; rezistența la canale laterale e partea grea.
- Pe hardware dedicat: cipuri cu contramăsuri fizice, limite de încercări,
  ștergerea cheilor la detectarea manipulării.

---

## 11. Inginerie socială — omul e veriga slabă

**Analogie.** Lacătul e perfect, ușa e de oțel, dar cineva sună și spune, cu
voce sigură: „sunt de la întreținere, deschideți, vă rog". Și ușa se deschide.

**Cum merge.** **Ingineria socială** (*social engineering*) atacă oamenii, nu
matematica: e-mailuri de tip phishing („contul tău va fi închis, autentifică-te
aici"), apeluri false de la „bancă" sau „suport tehnic", pagini copiate,
presiune și urgență fabricate. Criptografia nu poate apăra un secret pe care
utilizatorul îl dă de bunăvoie atacatorului.

**Cum te aperi.**

- Chei de acces (*passkeys*) și autentificare în doi pași rezistentă la phishing
  (WebAuthn/FIDO2): cheia e legată de domeniul real, deci o pagină falsă nu o
  poate folosi.
- Regula simplă: banca și suportul tehnic nu-ți cer niciodată parola sau codurile.
- Verifică cererile neobișnuite pe un canal separat, cunoscut dinainte.
- În organizații: proceduri clare pentru resetări de parolă și plăți, ca un
  singur om grăbit să nu poată deschide ușa.

---

## 12. Calculatoare cuantice: Shor și Grover

**Analogie.** Imaginează-ți un labirint. Un calculator obișnuit încearcă
drumurile pe rând, repede. Un calculator cuantic, pentru anumite labirinturi
speciale, poate „simți" structura întregului labirint deodată și găsește
ieșirea mult mai repede — dar numai pentru labirinturi cu o structură
matematică anume, nu pentru orice problemă.

**Cum merge.**

- **Algoritmul Shor** (Peter Shor, 1994) factorizează numere mari și rezolvă
  logaritmul discret în timp polinomial pe un calculator cuantic suficient de
  mare și corectat de erori. Asta **sparge complet** RSA, DH (*Diffie–Hellman*),
  ECDH și ECDSA/EdDSA — adică aproape toată criptografia cu cheie publică
  folosită azi pentru schimb de chei și semnături. Nu „le slăbește": le face
  inutile, indiferent de lungimea cheii practice.
- **Algoritmul Grover** (Lov Grover, 1996) accelerează căutarea neordonată:
  găsește un element printre `N` în aproximativ `sqrt(N)` pași, în loc de `N`.
  Pentru criptografia simetrică, asta **înjumătățește** securitatea efectivă
  în biți: AES-128 ajunge la ~64 de biți de securitate cuantică, AES-256 rămâne
  la ~128 — de aceea răspunsul la Grover e simplu: chei mai lungi. Hash-urile
  sunt afectate similar (preimaginea devine mai ușoară), deci SHA-256 rămâne
  confortabil, iar pentru marje mari se folosește SHA-384/512.

Starea reală, azi: calculatoarele cuantice existente sunt mult prea mici și
zgomotoase ca să ruleze Shor pe chei reale. Nu există un termen sigur; estimările
serioase vorbesc de ani până la decenii. Dar există o problemă care nu așteaptă:

### Harvest now, decrypt later — „recoltează acum, decriptează mai târziu"

**Analogie.** Cineva îți copiază toate scrisorile sigilate azi, deși nu le poate
deschide. Le pune într-un sertar. Peste 15 ani, când apare o mașină care deschide
orice sigiliu vechi, le citește pe toate.

**Cum merge.** Atacatorii cu resurse mari (în special state) pot înregistra azi
trafic criptat cu RSA/ECDH și îl pot decripta retroactiv, când calculatoarele
cuantice vor fi suficient de puternice. Pentru secrete care trebuie să rămână
secrete 10–30 de ani (date medicale, secrete de stat, proprietate intelectuală),
amenințarea e deja actuală, chiar dacă mașina nu există încă.

**Cum te aperi: criptografia post-cuantică.**

NIST a standardizat, în 2024, primii algoritmi rezistenți la calculatoare
cuantice, bazați pe probleme matematice diferite (rețele — *lattices* — în loc
de factorizare):

- **ML-KEM** (*Module-Lattice-Based Key-Encapsulation Mechanism*), cunoscut ca
  **Kyber**: pentru stabilirea unei chei secrete comune între două părți
  (înlocuitorul lui ECDH/X25519). Cheile și textele criptate sunt mai mari
  (sute până la ~1500 de octeți), dar viteza e bună.
- **ML-DSA** (*Module-Lattice-Based Digital Signature Algorithm*), cunoscut ca
  **Dilithium**: pentru semnături digitale (înlocuitorul lui ECDSA/Ed25519).
  Semnăturile sunt de ordinul a 2–5 kiloocteți, față de 64 de octeți la Ed25519.

În practică, tranziția se face **hibrid**: combini X25519 cu ML-KEM, astfel
încât secretul final e sigur dacă **oricare** dintre ele rezistă. Browserele și
serviciile mari (Chrome, Cloudflare, Signal cu PQXDH) fac deja asta. Pentru
criptografia simetrică nu schimbi algoritmul, ci lungimea: AES-256 sau
ChaCha20 cu cheie de 256 de biți rămân sigure și în era cuantică.

---

## Rezumatul capitolului

| Atac / greșeală | Ce se scurge | Apărarea scurtă |
|---|---|---|
| Brute force | cheia, dacă spațiul e mic | chei ≥128 biți, aleatorii |
| Dicționar | parola previzibilă | parole lungi unice, Argon2id |
| Timing | secretul, octet cu octet | comparații în timp constant |
| Padding oracle | textul clar, prin erori | AEAD; erori generice |
| Nonce reutilizat (GCM) | mesajele + cheia de autentificare | nonce unic; XChaCha20 |
| ECB | tiparul datelor | moduri autentificate cu nonce |
| MITM | tot traficul | TLS verificat, amprente de chei |
| Replay | acțiunea veche, repetată | nonce/secvență, marcaj temporal |
| Downgrade | negocierea, spre variante slabe | negociere autentificată, fără algoritmi vechi |
| Side channel | cheia, prin timp/curent/cache | implementări în timp constant |
| Inginerie socială | secretul, dat de bunăvoie | passkeys, verificare pe alt canal |
| Shor (cuantic) | RSA/ECC, complet | ML-KEM/Kyber, ML-DSA/Dilithium, hibrid |
| Grover (cuantic) | jumătate din biții simetrici | chei de 256 de biți |

## Exercițiu final

1. Un server compară token-uri de sesiune cu `==` și răspunde „token invalid".
   Explică, în 3–4 propoziții, cum ai recupera token-ul corect fără să-l
   ghicești întreg și ce funcție ai folosi în loc.
2. Ai criptat două fișiere cu AES-GCM, aceeași cheie și același nonce, din
   greșeală. Ce poate afla un atacator care are ambele fișiere criptate și
   știe că primul fișier începe cu `%PDF-`? Ce faci imediat după ce descoperi?
3. O aplicație criptează cookie-uri cu AES-CBC și arată erori diferite pentru
   „umplutură invalidă" și „sesiune expirată". Numește atacul, explică de ce
   funcționează și scrie varianta corectă de proiectare.
4. Datele tale trebuie să rămână secrete 25 de ani, dar traficul trece prin
   internet azi. Ce alegi pentru schimbul de chei și de ce nu e suficient
   X25519 singur? Ce faci pentru criptarea simetrică?
5. Rulează cele trei exemple legate în capitol
   ([`../exemple/nonce_reutilizat.py`](../exemple/nonce_reutilizat.py),
   [`../exemple/ecb_pinguin.py`](../exemple/ecb_pinguin.py),
   [`../exemple/comparare_in_timp_constant.py`](../exemple/comparare_in_timp_constant.py))
   și notează, pentru fiecare, ce ai observat și ce regulă practică rezultă.

Soluțiile sunt în [`../solutii.md`](../solutii.md), la secțiunea capitolului 06.
