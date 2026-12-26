# 08 — Glosar

> Toate prescurtările și cuvintele ciudate din acest repo, explicate simplu,
> în ordine alfabetică. Dacă întâlnești un termen necunoscut într-un capitol,
> caută-l aici.

| Prescurtare / termen | De la ce vine | Explicație simplă |
|---|---|---|
| 3DES | *Triple Data Encryption Standard* — standard triplu de criptare a datelor | DES aplicat de trei ori, ca să țină mai mult. Azi e retras: lent și cu blocuri mici. |
| AEAD | *Authenticated Encryption with Associated Data* — criptare autentificată cu date asociate | Criptare care și ascunde mesajul, și detectează orice modificare a lui. AES-GCM și ChaCha20-Poly1305 sunt AEAD. |
| AES | *Advanced Encryption Standard* — standard avansat de criptare | Cel mai folosit cifru simetric din lume. Chei de 128, 192 sau 256 de biți, blocuri de 128 de biți. |
| API | *Application Programming Interface* — interfață de programare a aplicațiilor | Setul de funcții prin care un program folosește o bibliotecă sau un serviciu. |
| Argon2id | Numele algoritmului Argon2, varianta „id" (hibridă) | Funcție lentă și consumatoare de memorie pentru stocarea parolelor. Alegerea modernă recomandată. |
| Base64 | Codificare în baza 64 | Transformă octeți în litere, cifre, `+` și `/`, ca să poată călători ca text. Nu e criptare: oricine o poate decoda. |
| bcrypt | „b" + *crypt* (funcția veche Unix de hash pentru parole) | Funcție lentă pentru parole, mai veche decât Argon2id, încă acceptabilă. |
| BEAST | *Browser Exploit Against SSL/TLS* — exploit de browser contra SSL/TLS | Atac vechi (2011) contra modului CBC în TLS 1.0, care putea decripta cookie-uri. |
| BLAKE | Numele familiei de funcții hash (BLAKE2, BLAKE3), de la numele inventatorilor | Hash-uri rapide și sigure. BLAKE3 e foarte rapid și poate lucra în paralel. |
| CA | *Certificate Authority* — autoritate de certificare | Instituția care semnează certificate și garantează că o cheie publică chiar aparține site-ului numit. |
| CBC | *Cipher Block Chaining* — înlănțuirea blocurilor criptate | Mod de criptare în care fiecare bloc depinde de blocul criptat anterior. Fără autentificare, e vulnerabil la padding oracle. |
| ChaCha20 | Numele cifrului (dansul „cha-cha" + 20 de runde) | Cifru de flux rapid, sigur și fără accelerare hardware. De obicei combinat cu Poly1305. |
| CIA | *Confidentiality, Integrity, Availability* — confidențialitate, integritate, disponibilitate | Cele trei proprietăți de bază ale securității informației: nimeni neautorizat nu citește, nimic nu se modifică pe ascuns, sistemul rămâne accesibil. |
| ciphertext | Engleză: „text cifrat" | Mesajul după criptare: arată ca zgomot aleatoriu și nu se poate citi fără cheie. |
| CSPRNG | *Cryptographically Secure Pseudo-Random Number Generator* — generator pseudo-aleatoriu sigur criptografic | Generator de numere aleatorii imprevizibile, potrivit pentru chei și token-uri. |
| CTF | *Capture The Flag* — capturează steagul | Competiție de securitate în care rezolvi provocări și găsești un „steag” (un text secret). Loc legal și bun de antrenament. |
| CTR | *Counter* — contor | Mod de criptare în care se criptează un contor crescător, iar rezultatul se combină cu mesajul prin XOR. Baza lui GCM. |
| Curve25519 | Curba eliptică cu parametrul 25519 | Curba modernă, rapidă și sigură folosită de X25519 și Ed25519. |
| DES | *Data Encryption Standard* — standard de criptare a datelor | Cifru vechi (1977), cu cheie de doar 56 de biți. Spart prin forță brută; nu se mai folosește. |
| DH | *Diffie–Hellman* (numele inventatorilor) | Metoda prin care două părți stabilesc un secret comun vorbind pe un canal public. |
| DNS | *Domain Name System* — sistemul numelor de domeniu | Agenda telefonică a internetului: traduce nume ca exemplu.ro în adrese IP. |
| Double Ratchet | Engleză: „dublu clichet" | Protocolul din Signal: cheile se schimbă la fiecare mesaj, ca un clichet care merge doar înainte, deci mesajele vechi rămân protejate chiar dacă o cheie e furată. |
| DSA | *Digital Signature Algorithm* — algoritm de semnătură digitală | Algoritm vechi de semnături, bazat pe logaritm discret. Azi se preferă Ed25519. |
| E2E | *End-to-End* — cap-la-cap | Criptare în care doar expeditorul și destinatarul pot citi mesajele; serverul din mijloc vede doar ciphertext. |
| ECB | *Electronic Codebook* — carte de coduri electronică | Cel mai simplu mod de criptare pe blocuri: blocuri identice dau rezultate identice, deci tiparul datelor se vede (pinguinul ECB). Nu-l folosi. |
| ECC | *Elliptic Curve Cryptography* — criptografie pe curbe eliptice | Criptografie cu cheie publică bazată pe curbe eliptice: chei mici, securitate mare. |
| ECDH | *Elliptic Curve Diffie–Hellman* — Diffie–Hellman pe curbe eliptice | Schimb de chei Diffie–Hellman făcut pe o curbă eliptică. X25519 e varianta modernă. |
| ECDSA | *Elliptic Curve Digital Signature Algorithm* — algoritm de semnătură digitală pe curbe eliptice | Semnături pe curbe eliptice. Sensibil la reutilizarea parametrului aleatoriu `k`. |
| Ed25519 | *Edwards-curve Digital Signature Algorithm* pe curba 25519 | Semnături moderne: mici, rapide, fără capcana parametrului `k`. Alegerea implicită azi. |
| EdDSA | *Edwards-curve Digital Signature Algorithm* — algoritm de semnătură digitală pe curbe Edwards | Familia de semnături din care face parte Ed25519. |
| entropie | Din fizică: măsură a dezordinii / imprevizibilității | Cât de imprevizibil e un secret, măsurat în biți. O parolă aleatorie de 80 de biți de entropie e practic neghicibilă. |
| FIDO2 | *Fast Identity Online 2* — identitate online rapidă, versiunea 2 | Standard pentru chei de securitate hardware și passkey-uri: autentificare fără parolă, rezistentă la phishing. |
| FREAK | *Factoring RSA Export Keys* — factorizarea cheilor RSA de export | Atac (2015) care forța folosirea unei chei RSA slabe, de 512 biți, rămasă din reguli vechi de export. |
| GCM | *Galois/Counter Mode* — modul Galois/contor | Mod AEAD pentru AES: criptează ca un flux și autentifică mesajul. Dezastru dacă reutilizezi nonce-ul cu aceeași cheie. |
| GHASH | *Galois Hash* — hash-ul Galois din GCM | Partea din AES-GCM care calculează eticheta de autentificare, cu matematică în corpul Galois. |
| GNU | *GNU's Not Unix* — GNU nu e Unix | Proiectul de software liber din care vine GPG (GNU Privacy Guard). |
| GPG | *GNU Privacy Guard* — gardianul GNU al intimității | Implementarea liberă a standardului OpenPGP, pentru criptarea și semnarea fișierelor și e-mailurilor. |
| HKDF | *HMAC-based Key Derivation Function* — funcție de derivare a cheilor bazată pe HMAC | Transformă un secret principal în mai multe chei separate, câte una pentru fiecare scop. |
| HMAC | *Hash-based Message Authentication Code* — cod de autentificare a mesajului bazat pe hash | Etichetă care dovedește că mesajul vine de la cineva cu cheia și nu a fost modificat. |
| HSTS | *HTTP Strict Transport Security* — securitate strictă de transport HTTP | Regulă prin care un site spune browserului: „vorbește cu mine doar prin HTTPS”, contra atacurilor de downgrade. |
| HTTPS | *HyperText Transfer Protocol Secure* — protocol securizat de transfer hipertext | HTTP (webul) peste TLS: conexiune criptată și autentificată către site. |
| IV | *Initialization Vector* — vector de inițializare | Valoare de pornire, unică per mesaj, care face ca același text clar să dea ciphertext diferit. Rudă cu nonce-ul. |
| JSON | *JavaScript Object Notation* — notația de obiecte JavaScript | Format text simplu pentru date structurate, folosit peste tot în API-uri și fișiere de configurare. |
| JWT | *JSON Web Token* — token web JSON | Token semnat, în format JSON, folosit pentru autentificare. Periculos dacă accepți algoritmul `none` sau nu verifici semnătura. |
| KDF | *Key Derivation Function* — funcție de derivare a cheilor | Transformă un secret (parolă sau cheie principală) în chei criptografice utilizabile. |
| MAC | *Message Authentication Code* — cod de autentificare a mesajului | Etichetă scurtă, calculată cu o cheie secretă, care dovedește integritatea și originea mesajului. |
| MD5 | *Message Digest 5* — rezumat de mesaj, versiunea 5 | Hash vechi, spart: coliziunile se găsesc ușor. Nu-l folosi pentru securitate. |
| MITM | *Man-in-the-Middle* — omul din mijloc | Atacator interpus între cele două părți, care citește sau modifică mesajele fără ca ele să știe. |
| ML-DSA | *Module-Lattice-Based Digital Signature Algorithm* — algoritm de semnătură digitală bazat pe rețele modulare | Numele NIST pentru Dilithium: semnături rezistente la calculatoare cuantice. |
| ML-KEM | *Module-Lattice-Based Key-Encapsulation Mechanism* — mecanism de încapsulare a cheii bazat pe rețele modulare | Numele NIST pentru Kyber: stabilirea unei chei comune, rezistentă la calculatoare cuantice. |
| NIST | *National Institute of Standards and Technology* — Institutul Național de Standarde și Tehnologie (SUA) | Instituția care standardizează algoritmii folosiți global: AES, SHA, ML-KEM, ML-DSA. |
| nonce | *Number used ONCE* — număr folosit o singură dată | Valoare unică per mesaj, pentru aceeași cheie. Nu e secretă, dar reutilizarea ei poate fi catastrofală. |
| OAEP | *Optimal Asymmetric Encryption Padding* — umplutură asimetrică optimă | Umplutura sigură pentru criptarea RSA. Fără ea, RSA „gol" e periculos. |
| OWASP | *Open Worldwide Application Security Project* — proiectul deschis mondial pentru securitatea aplicațiilor | Comunitate care publică ghiduri gratuite de securitate; recomandările lor pentru parole sunt o referință bună. |
| P-256 | Curba primă NIST cu 256 de biți (numită și secp256r1) | Curbă eliptică standard, folosită mult în TLS și în cipuri. |
| PBKDF2 | *Password-Based Key Derivation Function 2* — funcție de derivare a cheilor din parole, versiunea 2 | KDF vechi pentru parole, bazat pe repetarea unui hash. Mai slab decât Argon2id, dar încă întâlnit în standarde. |
| PFS | *Perfect Forward Secrecy* — secret perfect înainte | Proprietate prin care furarea cheii de azi nu decriptează mesajele de ieri, pentru că fiecare sesiune a avut chei efemere, șterse după folosire. |
| PGP | *Pretty Good Privacy* — intimitate destul de bună | Programul clasic (1991) de criptare a e-mailurilor și fișierelor; standardul se numește OpenPGP. |
| PKCS | *Public Key Cryptography Standards* — standarde de criptografie cu cheie publică | Familie de standarde (PKCS#1, PKCS#7 etc.) pentru formate și umpluturi în criptografia asimetrică. |
| PKI | *Public Key Infrastructure* — infrastructura cheilor publice | Sistemul de certificate și autorități (CA) care leagă cheile publice de identități reale. |
| plaintext | Engleză: „text clar" | Mesajul original, lizibil, înainte de criptare (sau după decriptare). |
| Poly1305 | Numele algoritmului (polinom modulo 2^130 − 5) | MAC foarte rapid, folosit împreună cu ChaCha20 și AES în construcții AEAD. |
| PQXDH | *Post-Quantum Extended Diffie–Hellman* — Diffie–Hellman extins post-cuantic | Stabilirea inițială a cheii în Signal, întărită cu ML-KEM contra calculatoarelor cuantice. |
| PRNG | *Pseudo-Random Number Generator* — generator de numere pseudo-aleatorii | Program care produce o secvență ce pare aleatorie, pornind de la o sămânță. Nu orice PRNG e sigur pentru criptografie (vezi CSPRNG). |
| PSS | *Probabilistic Signature Scheme* — schemă probabilistică de semnătură | Umplutura modernă, sigură, pentru semnăturile RSA. |
| RC4 | *Rivest Cipher 4* — cifrul lui Rivest, numărul 4 | Cifru de flux vechi, cu părtiniri statistice; interzis în TLS modern. |
| RNG | *Random Number Generator* — generator de numere aleatorii | Termen general pentru orice sursă de aleatoriu, hardware sau software. |
| RSA | *Rivest–Shamir–Adleman* (numele inventatorilor) | Algoritmul clasic cu cheie publică, bazat pe factorizarea numerelor mari. Spart de algoritmul Shor pe un calculator cuantic mare. |
| salt | Engleză: „sare" | Valoare aleatorie, unică per parolă, adăugată înainte de hash, ca parole identice să dea hash-uri diferite și tabelele precalculate să nu funcționeze. |
| scrypt | „s" + *crypt* | Funcție lentă și consumatoare de memorie pentru parole; folosită și de unealta age pentru criptarea cu parolă. |
| secp256k1 | Curba eliptică de 256 de biți folosită de Bitcoin | Curba din Bitcoin și Ethereum; diferită de P-256 a lui NIST. |
| SHA | *Secure Hash Algorithm* — algoritm sigur de hash | Familia de hash-uri standard: SHA-256 și SHA-512 sunt sigure; SHA-1 e spart. |
| SSH | *Secure Shell* — shell securizat | Protocol pentru administrarea la distanță a calculatoarelor, criptat și autentificat. |
| SSL | *Secure Sockets Layer* — stratul de socket-uri securizate | Predecesorul lui TLS. Toate versiunile SSL sunt sparte; numele a rămas în limbaj. |
| TLS | *Transport Layer Security* — securitatea stratului de transport | Protocolul care criptează conexiunile web (HTTPS) și multe altele. Versiunea curentă: TLS 1.3. |
| UUID | *Universally Unique Identifier* — identificator unic universal | Identificator de 128 de biți, generat ca să nu se repete practic niciodată. Unic nu înseamnă secret sau imprevizibil. |
| X25519 | Schimb de chei Diffie–Hellman pe Curve25519 | Metoda modernă de stabilire a unei chei comune: chei de 32 de octeți, rapidă, greu de folosit greșit. |
| XChaCha20 | ChaCha20 cu nonce extins (*eXtended-nonce*) | ChaCha20 cu nonce de 192 de biți, deci nonce-ul poate fi generat aleatoriu fără frică de coliziune. De obicei: XChaCha20-Poly1305. |
| XOR | *Exclusive OR* — SAU exclusiv | Operație pe biți: rezultatul e 1 doar dacă biții diferă. Inima cifrurilor de flux: mesaj XOR flux de cheie = ciphertext. |
