# Exerciții

Exerciții pentru fiecare capitol, de la 00 la 07: o parte de gândire, o parte
practică, pe exemplele din folderul `exemple/`. Încearcă singur mai întâi —
greșeala făcută aici e gratuită, în producție costă.

> **Soluțiile sunt într-un fișier separat: [`solutii.md`](solutii.md)**,
> cu aceeași numerotare. Nu te uita la ele înainte să încerci. Dacă te blochezi
> mai mult de 20 de minute la un exercițiu, citește soluția, închide-o și
> reface exercițiul din memorie.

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

**00.1 (gândire)** Un coleg spune: „am codificat parola în Base64, deci e
criptată". Explică-i, în 2–3 propoziții și cu o analogie, de ce greșește și ce
ar trebui să facă în schimb dacă o stochează pe server.

**00.2 (gândire)** Pentru fiecare situație, spune care dintre cele trei scopuri
CIA (*Confidentiality, Integrity, Availability* — confidențialitate,
integritate, disponibilitate) e încălcat: (a) cineva citește mesajele private
ale altcuiva; (b) cineva modifică suma dintr-un ordin de plată fără să fie
observat; (c) un atac de tip *denial of service* doboară site-ul unei bănci.

**00.3 (gândire)** Principiul lui Kerckhoffs spune că sistemul trebuie să rămână
sigur chiar dacă atacatorul cunoaște algoritmul. De ce e „algoritmul meu e
secret, deci e sigur" o strategie proastă? Dă două motive concrete.

**00.4 (practică)** Rulează `exemple/base64_nu_e_criptare.py`. Apoi, în Python,
codifică în Base64 textul `parola-mea-secreta` și decodifică-l înapoi fără
nicio cheie. Ce ai demonstrat?

## Capitolul 01 — Hash: amprenta datelor

**01.1 (gândire)** De ce nu poți „decripta" un hash SHA-256 ca să obții mesajul
original? Ce proprietate a funcțiilor hash face asta imposibil intenționat și
de ce e utilă pentru stocarea parolelor?

**01.2 (gândire)** Explică paradoxul zilei de naștere aplicat la hash-uri: de ce
o coliziune pentru un hash de 128 de biți se găsește după aproximativ 2^64 de
încercări, nu după 2^128?

**01.3 (gândire)** Două conturi au aceeași parolă, dar hash-urile stocate în baza
de date sunt diferite. Cum e posibil și de ce e bine? Ce s-ar întâmpla fără
acest mecanism, la o scurgere a bazei de date?

**01.4 (practică)** Rulează `exemple/hash_si_avalanse.py`. Schimbă o singură
literă din mesajul de intrare și compară hash-urile: câte caractere hexazecimale
se schimbă, aproximativ? Apoi rulează `exemple/hmac_demo.py` și modifică un
singur octet din mesaj: ce se întâmplă la verificare și de ce nu ajunge un hash
simplu, fără cheie, pentru același scop?

## Capitolul 02 — Criptare simetrică

**02.1 (gândire)** De ce nu e suficient ca un cifru să ascundă mesajul? Ce
proprietate în plus aduce criptarea autentificată (AEAD) și ce atac din
capitolul 06 previne ea?

**02.2 (gândire)** Un prieten criptează un fișier cu AES în modul ECB și spune
„e AES, deci e sigur". Ce îi arăți ca să-l convingi că greșește și ce mod îi
recomanzi?

**02.3 (gândire)** Nonce-ul nu e secret și se salvează lângă mesaj. Atunci de ce
e catastrofal să-l reutilizezi cu aceeași cheie în AES-GCM? Explică mecanismul
în 3–4 propoziții.

**02.4 (practică)** Rulează `exemple/aes_gcm.py` și
`exemple/chacha20_poly1305.py`. În fiecare, modifică un octet din ciphertext
înainte de decriptare și notează ce eroare primești. Apoi rulează
`exemple/ecb_pinguin.py` și descrie ce se vede în imaginea criptată ECB față de
cea criptată cu un mod corect.

## Capitolul 03 — Criptare asimetrică

**03.1 (gândire)** Explică, cu analogia cutiei poștale, diferența dintre a
cripta pentru cineva și a semna ceva: ce cheie folosești în fiecare caz și ce
poate verifica oricine?

**03.2 (gândire)** De ce nu criptezi direct un fișier mare cu RSA, ci folosești
criptare hibridă? Descrie pașii: ce se criptează cu cheia publică, ce se
criptează cu cheia simetrică și de ce.

**03.3 (gândire)** Un site are HTTPS, dar browserul avertizează că certificatul
nu e valid pentru domeniul accesat. Ce atac ar putea fi în desfășurare (MITM)
și de ce „continuă oricum" anulează protecția?

**03.4 (practică)** Rulează `exemple/rsa_baza.py`, `exemple/x25519_schimb.py` și
`exemple/ed25519_semnatura.py`. Pentru fiecare, notează: ce chei se generează,
ce se publică, ce rămâne secret. La semnătură, modifică un octet din mesaj după
semnare și verifică din nou: ce se întâmplă?

## Capitolul 04 — Schimb de chei și protocoale

**04.1 (gândire)** Alice și Bob stabilesc o cheie prin Diffie–Hellman pe un canal
public, fără autentificare. Cum îi poate păcăli un MITM și ce ingredient lipsește
din protocol?

**04.2 (gândire)** Ce înseamnă *forward secrecy* (PFS, *Perfect Forward Secrecy*)
și de ce furarea cheii private de azi nu trebuie să decripteze conversațiile de
ieri? Ce mecanism face asta posibil?

**04.3 (gândire)** De ce derivi mai multe chei dintr-un secret principal cu HKDF,
în loc să folosești aceeași cheie pentru criptare, autentificare și sesiunea
următoare? Dă un scenariu concret de pagubă.

**04.4 (practică)** Rulează `exemple/diffie_hellman_jucarie.py` și
`exemple/hkdf_demo.py`. La primul, verifică faptul că ambele părți ajung la
același secret fără să-l trimită vreodată. La al doilea, derivă două chei cu
etichete diferite din același secret și arată că sunt complet diferite; ce se
întâmplă dacă schimbi eticheta cu un singur caracter?

## Capitolul 05 — Parole și aleatoriu

**05.1 (gândire)** De ce e SHA-256 o alegere proastă pentru stocarea parolelor,
deși e un hash sigur? Ce proprietate vrei, de fapt, de la funcția de stocare a
parolelor și ce algoritm o oferă?

**05.2 (gândire)** Compară o parolă de 8 caractere alese de om (`Mihai2020!`) cu o
frază-parolă din 5 cuvinte aleatorii. Care rezistă mai bine unui atac cu
dicționar și de ce contează entropia, nu „complexitatea" vizuală?

**05.3 (gândire)** De ce nu ai voie să generezi chei sau token-uri cu `random`
din Python sau `Math.random` din JavaScript? Ce folosești în schimb și ce
proprietate are generatorul corect (CSPRNG)?

**05.4 (practică)** Rulează `exemple/parole_pbkdf2.py` și
`exemple/aleatoriu_sigur.py`. La primul, măsoară cât durează o verificare și
gândește-te câte parole ar putea încerca un atacator pe secundă, față de un
hash rapid. La al doilea, generează mai multe token-uri și verifică faptul că
nu se repetă și nu urmează un tipar evident.

## Capitolul 06 — Atacuri și greșeli

**06.1 (gândire)** O cheie are 56 de biți, alta 128. La un miliard de încercări
pe secundă, cât durează, în cel mai rău caz, spargerea fiecăreia prin brute
force? De ce „de două ori mai mulți biți" nu înseamnă „de două ori mai greu"?

**06.2 (gândire)** Un server răspunde „umplutură invalidă" pentru unele mesaje
modificate și „sesiune expirată" pentru altele, decriptând cookie-uri AES-CBC
fără autentificare. Numește atacul, explică de ce funcționează și scrie
proiectarea corectă.

**06.3 (gândire)** Explică diferența dintre algoritmul Shor și algoritmul Grover
pentru criptografia de azi: ce sparge fiecare, ce rămâne sigur și ce faci
practic în fiecare caz (ML-KEM/Kyber, ML-DSA/Dilithium, chei mai lungi).
Include ideea de *harvest now, decrypt later*.

**06.4 (practică)** Rulează `exemple/nonce_reutilizat.py` și
`exemple/comparare_in_timp_constant.py`. La primul, explică în scris de ce
XOR-ul celor două ciphertext-uri dezvăluie XOR-ul textelor clare. La al doilea,
descrie ce măsoară un timing attack și de ce comparația în timp constant îl
oprește. Bonus: descrie un atac de tip replay și unul de tip downgrade pe un
sistem inventat de tine, cu apărarea pentru fiecare.

## Capitolul 07 — Cum alegi în practică

**07.1 (gândire)** Completează din memorie tabelul de decizie: parole stocate,
fișiere criptate, mesaje între oameni, semnături, schimb de chei, integritate
de fișier, MAC. Pentru fiecare, o alegere și un motiv scurt.

**07.2 (gândire)** Un coleg a inventat un cifru „mai rapid decât AES, cu
algoritm secret". Scrie-i răspunsul: trei argumente concrete împotriva folosirii
în producție și alternativa pe care i-o propui (bibliotecă, algoritm).

**07.3 (gândire)** Aplicația ta de note criptate pierde, pentru un utilizator,
parola și cheia, fără backup. Ce îi spui, ce opțiuni reale are și ce ai fi
trebuit să proiectezi din start ca situația să nu fie fără ieșire?

**07.4 (practică)** Ia checklist-ul din capitolul 07 și aplică-l pe un proiect
propriu sau pe un serviciu pe care îl folosești zilnic. Notează trei puncte la
care răspunsul e „nu" sau „nu știu", riscul concret al fiecăruia și primul pas
de remediere. Bonus: criptează un fișier de test cu unealta `age` (dacă e
instalată) sau descrie pașii exacți pe care i-ai urma.
