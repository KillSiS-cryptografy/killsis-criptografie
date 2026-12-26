# Criptografia explicată simplu

Toată criptografia, explicată ca pentru un copil de 5 ani — apoi cum
funcționează de fapt, apoi cum o pui în practică, cu exemple de cod pe care
le poți rula.

Fiecare capitol urmează aceeași rețetă:

1. **Analogie simplă** — lacăte, cutii poștale, amprente, vopsele care se amestecă.
2. **Cum funcționează de fapt** — mecanismul real, fără minciuni frumoase.
3. **Ce înseamnă numele** — fiecare prescurtare desfăcută: SHA-256 vine de la
   *Secure Hash Algorithm* cu 256 de biți, ChaCha20 de la dansul cha-cha și
   cele 20 de runde, RSA de la Rivest, Shamir și Adleman. Nimic nu rămâne
   „așa se cheamă, nu întreba”.
4. **Când folosești / când nu** și **greșeli clasice**.
5. **Exemplu practic** rulabil și un **exercițiu**.

## Cum citești

În ordine, de la 00 la 08. Fiecare capitol se sprijină pe cele dinainte.
Dacă te împiedici de un cuvânt, caută-l în [glosar](capitole/08-glosar.md) —
toate prescurtările din repo sunt acolo, explicate simplu.

## Cuprins

| Capitol | Ce înveți |
|---|---|
| [00 — Introducere](capitole/00-introducere.md) | Ce e criptografia, plaintext/ciphertext/cheie, principiul lui Kerckhoffs, CIA, de ce Base64 nu e criptare |
| [01 — Hash](capitole/01-hash.md) | SHA-256, MD5, BLAKE, avalanșă, coliziuni, salt, HMAC, parole cu Argon2id/bcrypt/PBKDF2 |
| [02 — Criptare simetrică](capitole/02-criptare-simetrica.md) | AES, modurile ECB/CBC/CTR/GCM, IV și nonce, ChaCha20-Poly1305, de ce DES și RC4 au murit |
| [03 — Criptare asimetrică](capitole/03-criptare-asimetrica.md) | Cheie publică/privată, RSA, curbe eliptice, X25519, Ed25519, certificate, PKI, TLS și HTTPS |
| [04 — Schimb de chei și protocoale](capitole/04-schimb-de-chei-si-protocoale.md) | HKDF, forward secrecy, Double Ratchet (Signal), Noise, WireGuard, PGP/GPG, SSH |
| [05 — Aleatoriu și entropie](capitole/05-aleatoriu-si-entropie.md) | RNG/PRNG/CSPRNG, `/dev/urandom`, de ce `Math.random()` e periculos, UUID |
| [06 — Atacuri și greșeli](capitole/06-atacuri-si-greseli.md) | Brute force, timing, padding oracle, nonce reutilizat, pinguinul ECB, MITM, cuantic și post-cuantic |
| [07 — Cum alegi în practică](capitole/07-cum-alegi-in-practica.md) | Tabel de decizie, de ce nu-ți inventezi criptografia, libsodium, age, gestionarea cheilor |
| [08 — Glosar](capitole/08-glosar.md) | Toate prescurtările, alfabetic: de la ce vin și ce înseamnă, simplu |

Plus [exercitii.md](exercitii.md) (32 de exerciții, câte 4 per capitol) și
[solutii.md](solutii.md) — soluțiile sunt în fișier separat, ca să nu le vezi
din greșeală înainte să încerci.

## Exemplele practice

În [`exemple/`](exemple/) sunt 15 programe mici în Python, câte unul per
concept: hash și avalanșă, HMAC, parole, AES-GCM, ChaCha20-Poly1305,
pinguinul ECB, nonce reutilizat (exemplu de **așa nu**), Diffie–Hellman cu
numere de jucărie, X25519, Ed25519, RSA, HKDF, aleatoriu sigur, comparare în
timp constant, Base64.

Rulezi oricare așa:

```bash
python3 exemple/hash_si_avalanse.py
python3 exemple/aes_gcm.py
```

Unele exemple folosesc doar biblioteca standard Python. Cele cu AES, ChaCha20,
X25519, Ed25519 și RSA au nevoie de biblioteca `cryptography`:

```bash
pip install -r requirements.txt
```

Dacă lipsește, programul îți spune exact asta, în română, în loc să crape cu
o eroare urâtă.

Testele rulează toate exemplele și verifică rezultatele de bază:

```bash
python3 tests/test_exemple.py
```

## Notă cinstită

Ăsta e un repo de învățare. Te duce de la zero la „înțeleg ce aleg și de ce”,
dar nu înlocuiește un manual serios, un curs universitar sau un audit de
securitate. Pentru sisteme reale: folosește biblioteci mature (libsodium,
`cryptography`), nu-ți inventa algoritmii și, dacă miza e mare, plătește un
audit. Capitolul 07 explică de ce.

Licență: MIT. Citește, copiază, învață, dă mai departe.
