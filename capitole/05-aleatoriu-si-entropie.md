# 05 — Aleatoriu și entropie: de ce zarul cinstit contează

## Analogia simplă, ca pentru un copil de 5 ani

Imaginează-ți că ascunzi o bomboană sub unul dintre două pahare. Prietenul tău trebuie să ghicească sub care pahar e bomboana.

Dacă alegi paharul aruncând o monedă cinstită, prietenul are o șansă din două. Corect pentru amândoi.

Dar dacă alegi mereu paharul din stânga, prietenul învață repede și ghicește mereu. Nu mai e un joc. E un tipar.

Acum imaginează-ți că ascunzi bomboana aruncând moneda de multe ori și urmând un plan complicat. Cu fiecare aruncare cinstită, numărul de posibilități se dublează. După destule aruncări, nimeni nu mai poate ghici planul. Ar trebui să încerce atât de multe variante, încât nu i-ar ajunge toată viața.

Asta face criptografia cu aleatoriul: cheile, parolele generate și numerele secrete sunt, în esență, rezultate ale multor aruncări cinstite de monedă. Dacă monedele sunt măsluite sau previzibile, toată încuietoarea devine teatru: arată solid, dar se deschide cu o ghicire bună.

Mai ține minte o imagine: zarul. Un zar cinstit are șase fețe, la fel de probabile. Un zar măsluit cade aproape mereu pe aceeași față. În criptografie, un generator previzibil este un zar măsluit, chiar dacă numerele „par” aleatorii la prima vedere.

## Cum funcționează de fapt, pe scurt

Calculatoarele sunt, prin natura lor, previzibile. Dacă le dai aceleași date de intrare, dau aceleași rezultate. Asta e o calitate pentru programe obișnuite. Dar pentru secrete, previzibilitatea e otravă.

De aceea, sistemele moderne adună aleatoriu din lumea fizică: zgomote electrice, momente exacte ale apăsărilor de taste, mișcări ale mouse-ului, întârzieri ale rețelei și alte surse greu de ghicit. Din acest material brut, sistemul produce numere aleatorii sigure, pe care programele le cer atunci când au nevoie de secrete.

Regula de aur a capitolului:

> Pentru orice secret, folosește generatorul sigur al sistemului
> sau biblioteca standard de secrete a limbajului tău.
> Nu inventa tu aleatoriu din ceas, din dată sau din formule simple.

## Entropie: cât de mult nu poți ghici

### Ce înseamnă cuvântul

**Entropia**, în acest context, măsoară cât de imprevizibil este ceva. Se măsoară în biți. Un bit este cea mai mică unitate de informație: 0 sau 1.

Analogia cu moneda: o aruncare cinstită de monedă are exact 1 bit de entropie. Două rezultate la fel de probabile: cap sau pajură. Atacatorul trebuie să încerce, în medie, jumătate din variante.

Fiecare bit în plus dublează numărul de posibilități:

| Biți de entropie | Posibilități | Imagine |
|---|---|---|
| 1 | 2 | o monedă |
| 2 | 4 | două monede |
| 10 | 1.024 | cam o mie de variante |
| 20 | aproximativ un milion | un oraș mic de variante |
| 40 | aproximativ un trilion | imposibil de încercat manual |
| 80 | enorm | greu chiar și pentru calculatoare puternice |
| 128 | astronomic | standard pentru chei simetrice moderne |

Observă salturile: nu adunăm posibilități, le înmulțim. De aceea, câțiva biți în plus schimbă complet jocul.

### Entropie nu înseamnă lungime

O parolă lungă poate avea entropie mică. De exemplu, o frază celebră, citată din filme, este lungă, dar atacatorul o încearcă devreme, pentru că o are în listele lui de candidate. Lungimea ajută numai dacă alegerile au fost cu adevărat imprevizibile.

La fel, un număr cu multe cifre, generat dintr-o dată de naștere, are entropie mică: atacatorul încearcă datele plauzibile, nu toate numerele posibile.

Întrebarea corectă nu este „cât de lung e secretul?”, ci „câte variante ar trebui să încerce atacatorul, realist?”.

### Zaruri, monede și cuvinte

Dacă alegi cuvinte dintr-o listă mare, cu zaruri cinstite, poți calcula entropia exact. De exemplu, o listă de 7.776 de cuvinte: fiecare cuvânt ales cu adevărat aleatoriu aduce cam 12,9 biți. Șase astfel de cuvinte dau aproximativ 77 de biți. Asta e o frază de acces puternică și, totuși, memorabilă.

Metoda aceasta se numește adesea „zaruri și cuvinte” și este folosită pentru fraze de acces serioase. Important: cuvintele trebuie alese de zar, nu de tine. Oamenii aleg cuvinte previzibile: nume, animale preferate, ani. Zarurile nu au preferințe.

## RNG, PRNG, CSPRNG

### Ce înseamnă numele

**RNG** vine de la *Random Number Generator*, adică „generator de numere aleatorii”. Este termenul general pentru orice produce numere aleatorii.

**PRNG** vine de la *Pseudo-Random Number Generator*, adică „generator de numere pseudo-aleatorii”. „Pseudo” înseamnă „aparent, dar nu cu adevărat”. Un PRNG este un algoritm: pornește de la o valoare inițială, numită sămânță, și calculează un șir lung de numere care par aleatorii, dar sunt complet determinate de sămânță. Aceeași sămânță produce mereu același șir.

**CSPRNG** vine de la *Cryptographically Secure Pseudo-Random Number Generator*, adică „generator de numere pseudo-aleatorii, sigur criptografic”. Este un PRNG proiectat special pentru secrete: chiar dacă atacatorul vede multe numere produse, nu poate prezice numerele următoare și nu poate reconstrui sămânța sau starea internă.

### Analogia simplă

- RNG: numele general pentru „mașina de aruncat monede”.
- PRNG obișnuit: o mașină cu un tipar ascuns. Dacă îi afli tiparul sau punctul de pornire, știi toate aruncările viitoare.
- CSPRNG: o mașină construită ca tiparul să nu poată fi aflat, nici măcar privind multe rezultate.

### De ce contează diferența

Pentru un joc, un PRNG obișnuit e perfect. Dacă cineva prezice următoarea carte din joc, nu moare nimeni.

Pentru o cheie criptografică, predicția înseamnă spargere totală. Dacă atacatorul poate regenera același șir ca tine, poate regenera cheia ta. Nu are nevoie să spargă matematica. Îi ajunge să ghicească sămânța.

De aceea:

| Nevoie | Generator potrivit |
|---|---|
| jocuri, simulări, amestecat o listă | PRNG obișnuit |
| chei, parole generate, jetoane de sesiune | CSPRNG, mereu |
| numere de loterie afișate public | CSPRNG, ca să nu poată fi prezise |

Un jeton de sesiune este un șir secret temporar, care dovedește că ești deja autentificat într-o aplicație.

## Semințe: punctul de pornire

O **sămânță**, în engleză *seed*, este valoarea inițială din care un PRNG își calculează șirul.

Analogie: sămânța e ca prima pagină a unui caiet de rețete. Din ea, mașina produce toate paginile următoare, în ordine. Cine are prima pagină poate retipări tot caietul.

Consecințe practice:

- Dacă sămânța e previzibilă, tot șirul e previzibil. Exemple de semințe rele: ora curentă, data, numărul procesului, numele utilizatorului, o valoare fixă scrisă în cod.
- Dacă sămânța e un secret aleatoriu puternic, șirul unui CSPRNG este sigur de folosit.
- Două dispozitive cu aceeași sămânță produc aceleași „secrete”. Asta s-a întâmplat în lumea reală, la dispozitive ieftine care porneau mereu din aceeași stare. Cheile lor „unice” erau, de fapt, identice sau ușor de ghicit.

Regula practică: nu-ți semăna tu generatorul pentru secrete. Lasă sistemul de operare să o facă, din entropia adunată de el. Sistemul de operare este programul principal care conduce calculatorul.

Greșeală clasică: „am pus sămânța ca ora în milisecunde, deci e aleatoriu”. Nu este. Atacatorul știe aproximativ când ai generat cheia și poate încerca toate milisecundele din acea zi. Sunt puține. Le încearcă pe toate, rapid.

## /dev/urandom: fântâna de aleatoriu a sistemului

Pe sistemele de tip Linux, există un fișier special numit `/dev/urandom`. Nu e un fișier obișnuit, cu conținut salvat pe disc. Este o ușă către generatorul sigur al nucleului sistemului. Nucleul, în engleză *kernel*, este miezul sistemului de operare.

Când un program citește din `/dev/urandom`, primește octeți aleatorii, produși de CSPRNG-ul sistemului. Un octet este un grup de 8 biți. Acești octeți sunt potriviți pentru chei și alte secrete.

Analogie: `/dev/urandom` e fântâna publică a satului, alimentată dintr-un izvor adânc și curat. Nu-ți sapi tu o groapă în curte și nu declari apa bună. Te duci la fântână.

Detalii utile, fără mituri:

- Pe sistemele moderne, `/dev/urandom` este sigur pentru secrete, după ce sistemul a pornit și a adunat entropie inițială.
- Nu trebuie să aștepți „să se umple” entropia la fiecare citire. Generatorul modern produce mult aleatoriu sigur dintr-o stare inițială bine semănată.
- În practică, rareori citești tu direct din `/dev/urandom`. Biblioteca standard a limbajului o face pentru tine, prin funcțiile ei sigure de aleatoriu.

Pe alte sisteme de operare, ușa are alt nume, dar ideea e aceeași: sistemul oferă un CSPRNG, iar programele îl folosesc pentru secrete.

## De ce sunt periculoase generatoarele obișnuite

În multe limbaje există funcții celebre de aleatoriu, gândite pentru jocuri și simulări, nu pentru secrete.

Exemple:

- `Math.random()` în JavaScript;
- modulul `random` în Python, folosit fără grijă;
- funcții similare, vechi, din alte limbaje.

Aceste generatoare sunt PRNG-uri obișnuite. Sunt rapide și „par” aleatorii. Dar starea lor internă poate fi reconstruită din suficiente rezultate observate. Și semințele lor sunt adesea previzibile.

Analogie: e ca un zar care arată bine de la distanță, dar un jucător atent, după multe aruncări, învață tiparul și începe să parieze corect.

Concret, ce nu trebuie generat cu ele:

- parole;
- chei criptografice;
- jetoane de sesiune sau de resetare a parolei;
- coduri de verificare trimise prin mesaj;
- numere secrete pentru semnături.

Ce poți genera cu ele, fără grijă:

- poziția unui inamic într-un joc;
- amestecarea unei liste de melodii;
- date de test, fără valoare secretă.

Diferența nu e în cum arată numerele. Diferența e în ce se întâmplă dacă cineva le prezice.

## Modulul `secrets`: aleatoriu pentru secrete, în Python

Python are un modul numit `secrets`, adică „secrete” în engleză. El este construit exact pentru parole, jetoane și chei. În spate, folosește CSPRNG-ul sistemului de operare.

Idei de bază, fără cod aici (codul complet e în exemplul practic de mai jos):

- `secrets.token_bytes(n)` îți dă `n` octeți aleatorii siguri.
- `secrets.token_hex(n)` îți dă aceiași octeți ca text hexazecimal. Hexazecimal înseamnă scriere în baza 16, cu cifre și literele a–f.
- `secrets.choice(lista)` alege un element cu adevărat aleatoriu.
- `secrets.compare_digest(a, b)` compară două secrete într-un timp care nu trădează cât de mult se potrivesc. Comparația obișnuită se oprește la prima diferență, iar timpul măsurat poate trăda secretul, literă cu literă. Acest tip de scurgere se numește atac prin timp.

Regula în Python este simplă:

> `random` pentru jocuri și simulări.
> `secrets` pentru orice are valoare de secret.

Alte limbaje au echivalentele lor: funcții ale sistemului de operare sau ale bibliotecilor criptografice. Caută mereu varianta „sigură criptografic”, nu prima funcție de aleatoriu.

Exemplu practic: [aleatoriu_sigur.py](../exemple/aleatoriu_sigur.py)

## UUID: identificatori unici, nu secrete

### Ce înseamnă numele

UUID vine de la *Universally Unique Identifier*, adică „identificator unic universal”. Este un număr lung, scris de obicei ca text cu cratime, folosit ca etichetă unică pentru lucruri: un utilizator, un fișier, o comandă, o înregistrare.

### Versiunea 4

UUID-ul de versiunea 4, prescurtat adesea „UUID v4”, este generat aleatoriu, aproape în întregime. Din cei 128 de biți ai lui, 122 sunt aleatorii; restul marchează versiunea și varianta.

Cu 122 de biți aleatorii, probabilitatea ca două UUID-uri generate independent să coincidă este astronomic de mică. De aceea poți genera etichete unice fără să întrebi un server central „mai e liber numărul acesta?”.

### Capcana

Un UUID este o etichetă, nu o parolă. De obicei, este afișat public: în adrese web, în fișiere, în jurnale. Nu îl trata ca secret și nu îl folosi ca dovadă de identitate.

Și invers: dacă ai nevoie de un jeton secret, generează-l cu un CSPRNG, cu mărimea potrivită, nu „recicla” un UUID doar pentru că arată complicat. Unele generatoare vechi de UUID nu erau sigure criptografic. Eticheta unică și secretul sunt două meserii diferite.

## Generarea cheilor

O cheie bună este, înainte de toate, aleatorie bună. Matematica din capitolele anterioare presupune că numerele secrete au fost alese imprevizibil.

Reguli practice:

- Generează cheile cu biblioteca criptografică standard. Ea folosește CSPRNG-ul sistemului pentru tine.
- Respectă mărimile recomandate: de exemplu, 256 de biți pentru o cheie simetrică modernă, sau perechile standard pentru X25519 și Ed25519, explicate în capitolul anterior.
- Nu scurta cheia „ca să fie mai ușor de memorat”. Cheile nu sunt pentru memorat; sunt pentru păstrat în siguranță.
- Nu genera aceeași cheie pe două dispozitive, copiind sămânța sau starea generatorului.
- Dacă un dispozitiv abia a pornit prima dată, lasă sistemul să-și adune entropia înainte de a genera chei pe termen lung. Bibliotecile moderne gestionează, de obicei, asta.

Greșeală clasică, văzută în lumea reală: chei generate imediat după pornire, pe dispozitive identice, cu entropie aproape zero. Rezultatul: mii de dispozitive cu chei ghicibile sau identice, deși algoritmul criptografic era corect. Încuietoarea era bună; cheia era tăiată după un șablon public.

## Generarea parolelor

Parolele au două lumi diferite:

1. **Parole generate de calculator**, pentru conturi și servicii. Aici vrei entropie maximă: lungi, aleatorii, unice per cont. Le păstrezi într-un manager de parole, adică un program-seif care le memorează criptat pentru tine.
2. **Fraze de acces memorate de om**, pentru seiful de parole însuși sau pentru cheia privată. Aici vrei echilibru: destul de multă entropie, dar memorabilă. Metoda cu zaruri și cuvinte e potrivită.

Reguli care contează cu adevărat:

- O parolă diferită pentru fiecare cont. Dacă un site scapă parolele, celelalte conturi rămân închise.
- Lungimea bate complicarea forțată. O frază lungă, aleasă cu zaruri, bate o parolă scurtă cu simboluri previzibile, de genul literă mare la început și semn de exclamare la sfârșit.
- Nu inventa tu „aleatoriul” tastând la întâmplare. Oamenii sunt previzibili: mâna preferă anumite taste, mintea preferă anumite tipare. Lasă generatorul sigur să aleagă.
- Nu refolosi o parolă generată ca jeton sau ca cheie. Fiecare secret are meseria lui.

Și o notă despre stocare, pe scurt: site-urile serioase nu păstrează parola ta în clar. Păstrează o amprentă lentă și sărată a ei, calculată cu o funcție specială pentru parole. Sarea este o valoare aleatorie unică per utilizator, care împiedică atacurile pregătite dinainte, în masă. Dacă un site îți poate trimite parola veche înapoi, prin e-mail, înseamnă că o păstrează în clar. Acesta e un semn rău.

## Greșeli clasice, adunate la un loc

- Folosești `Math.random()` sau modulul `random` pentru jetoane.
- Semeni generatorul cu ora curentă.
- Crezi că o parolă lungă e automat puternică, deși e un citat celebru.
- Folosești un UUID ca parolă sau ca dovadă de identitate.
- Generezi chei pe un dispozitiv abia pornit, fără entropie.
- Compari secrete cu comparația obișnuită, scurgând informație prin timpul de răspuns.
- Îți scrii propriul generator „mai aleatoriu”, din formule inventate. Aproape sigur e mai slab decât cel al sistemului.

## Rezumat rapid

| Concept | O frază |
|---|---|
| Entropie | cât de mult trebuie să ghicească atacatorul, măsurat în biți |
| 1 bit | o monedă cinstită; fiecare bit în plus dublează variantele |
| RNG | numele general: generator de numere aleatorii |
| PRNG | algoritm determinist care imită aleatoriul, dintr-o sămânță |
| CSPRNG | PRNG sigur pentru secrete; rezultatele nu trădează viitorul |
| Sămânță | punctul de pornire; cine o știe, știe tot șirul |
| `/dev/urandom` | ușa către CSPRNG-ul sistemului, pe Linux |
| `random` / `Math.random()` | bune pentru jocuri, periculoase pentru secrete |
| `secrets` | modulul Python pentru parole, jetoane și chei |
| UUID v4 | etichetă unică aleatorie, nu secret |
| Parolă bună | lungă, aleatorie, unică per cont, păstrată în seif |

## Exercițiu scurt

Fără să cauți soluția, răspunde în scris, cu cuvintele tale:

1. Un coleg generează jetoane de sesiune cu `Math.random()` și spune: „Uite ce numere complicate ies, nimeni nu le ghicește.” Ce îi răspunzi, în maximum trei fraze?
2. O frază de acces are 6 cuvinte alese cu zaruri, dintr-o listă de 7.776 de cuvinte. Cam câți biți de entropie are și de ce contează zarurile, nu alegerea „la inspirație”?
3. Două dispozitive identice, abia pornite, generează fiecare câte o cheie pe termen lung. Ce poate merge rău, deși algoritmul criptografic e corect?
