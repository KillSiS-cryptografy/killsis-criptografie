# 04 — Schimb de chei și protocoale: cum vorbesc programele în secret

## Analogia simplă, ca pentru un copil de 5 ani

Imaginează-ți că tu și prietenul tău vreți să vorbiți în secret într-o curte plină de oameni care ascultă.

Mai întâi faceți strângerea voastră secretă de mână. Așa ajungeți, amândoi, la același cuvânt secret, fără să-l spuneți cu voce tare. Asta a fost schimbul de chei din capitolul anterior, cu amestecul de vopsele.

Dar un singur cuvânt secret, folosit la nesfârșit, e o idee proastă. Dacă cineva îl află mâine, poate citi tot ce ați vorbit vreodată.

Așa că faceți mai deștept:

- Din cuvântul secret principal scoateți cuvinte mai mici, câte unul pentru fiecare conversație. Ca și cum ați tăia felii dintr-un tort secret.
- Pentru fiecare conversație nouă, faceți o strângere nouă de mână.
- După ce conversația se termină, aruncați cuvântul folosit. Îl uitați intenționat.
- Dacă un cuvânt ajunge pe mâini greșite, paguba e limitată la o singură conversație.

Asta este, în esență, tot capitolul: cum transformi un secret comun în chei bune, cum limitezi paguba când ceva se fură și cum construiești conversații întregi, sigure, peste rețele nesigure.

Mai ține minte o analogie: secretul comun brut e ca un aluat crud. Nu-l mănânci așa. Îl treci prin cuptor și scoți pâini diferite: o pâine pentru criptare într-un sens, o pâine pentru criptare în sensul celălalt, o pâine pentru confirmare. Cuptorul acesta se numește KDF. Îl explicăm imediat.

## Cum funcționează de fapt, pe scurt

Un protocol bun de conversație sigură face, de obicei, aceste lucruri:

1. **Autentificare**: fiecare parte dovedește cine este. Autentificare înseamnă „dovedirea identității”.
2. **Schimb de chei**: părțile ajung la un secret comun, de exemplu prin X25519, explicat în capitolul anterior.
3. **Derivare**: secretul comun este transformat în chei de sesiune, printr-o funcție specială, numită KDF.
4. **Confirmare**: fiecare parte dovedește că a obținut aceleași chei.
5. **Conversație**: mesajele sunt criptate simetric, rapid, cu cheile de sesiune.
6. **Reînnoire**: cheile se schimbă periodic sau la fiecare mesaj, iar cheile vechi se șterg.

Dacă lipsește unul dintre pași, apar găuri. Fără autentificare, vorbești criptat cu un impostor. Fără derivare corectă, cheile pot fi slabe sau refolosite greșit. Fără ștergerea cheilor vechi, furtul de azi deschide trecutul.

## KDF: cuptorul care face chei din secrete

### Ce înseamnă numele

KDF vine de la *Key Derivation Function*, adică „funcție de derivare a cheilor”. A deriva înseamnă „a obține ceva nou, pornind de la altceva”.

Un KDF primește un material secret de intrare și produce una sau mai multe chei curate, de mărimea dorită.

### De ce nu folosești secretul brut direct

Secretul comun din X25519 nu este o cheie perfectă:

- poate avea o structură matematică specială;
- nu are neapărat mărimea potrivită pentru algoritmul simetric;
- ai nevoie de mai multe chei diferite, nu de una singură: una pentru fiecare sens de conversație, poate una pentru confirmare, poate una pentru următoarea etapă a protocolului.

Dacă folosești același secret brut în mai multe roluri, un atac asupra unui rol poate afecta celelalte roluri. KDF-ul separă rolurile curat. Fiecare cheie derivată poartă o etichetă de context, de exemplu „cheie client spre server” sau „cheie server spre client”. Schimbi eticheta, obții o cheie complet diferită, chiar dacă secretul de pornire e același.

Analogie: același aluat, dar forme diferite de pâine, fiecare cu ștampila ei. Nu poți folosi pâinea de confirmare ca pâine de criptare.

### HKDF

HKDF vine de la *HMAC-based Key Derivation Function*, adică „funcție de derivare a cheilor bazată pe HMAC”.

HMAC vine, la rândul lui, de la *Hash-based Message Authentication Code*, adică „cod de autentificare a mesajului, bazat pe amprentă hash”. Un HMAC este ca o semnătură simetrică scurtă: cine are cheia poate produce codul, cine are cheia îl poate verifica, cine nu are cheia nu îl poate falsifica.

HKDF lucrează în doi pași:

1. **Extragere**: ia secretul brut, poate neuniform, și îl „stoarce” într-un secret concentrat, uniform. Poate folosi și o sare publică, numită *salt* în engleză. Sarea nu trebuie să fie secretă; rolul ei e separarea contextelor.
2. **Expandare**: din secretul concentrat produce câte chei vrei, fiecare cu eticheta ei de context, numită *info* în specificație.

HKDF este folosit în TLS modern (TLS vine de la *Transport Layer Security*, „securitatea stratului de transport”, explicat în capitolul anterior), în Signal și în multe alte protocoale. Este simplu, analizat mult și greu de folosit greșit, dacă respecți etichetele de context.

### Când folosești KDF și când nu

Folosește un KDF când:

- ai un secret comun dintr-un schimb de chei și ai nevoie de chei de sesiune;
- ai nevoie de mai multe chei separate din același secret;
- vrei chei de mărimi diferite pentru algoritmi diferiți.

Nu confunda KDF-ul pentru secrete deja aleatorii cu derivarea din parolă. Parolele umane sunt slabe și previzibile. Pentru parole se folosesc funcții lente, speciale, despre care vorbim în capitolul despre aleatoriu și parole. HKDF este rapid intenționat, pentru că intrarea lui este deja un secret puternic, aleatoriu.

### Greșeli clasice

- Folosești secretul comun brut direct ca cheie simetrică.
- Derivi aceeași cheie pentru ambele sensuri ale conversației.
- Refolosești aceeași etichetă de context în protocoale diferite.
- Inventezi tu un KDF din operații de amprentare puse la întâmplare.

Exemplu practic: [hkdf_demo.py](../exemple/hkdf_demo.py)

## Chei de sesiune

O **cheie de sesiune** este o cheie simetrică temporară, folosită pentru o singură conversație sau pentru o perioadă scurtă.

Analogie: e ca o brățară de acces la un concert. Valabilă azi, la evenimentul acesta. Mâine nu mai valorează nimic. Dacă o pierzi, paguba e limitată.

De ce nu criptezi totul direct cu cheile pe termen lung? Din trei motive:

- **Viteză**: criptarea simetrică e mult mai rapidă.
- **Limitarea pagubei**: o cheie de sesiune furată deschide doar sesiunea ei.
- **Igienă**: cheile pe termen lung sunt folosite rar, deci sunt expuse mai puțin.

Reguli practice pentru chei de sesiune:

- Generează-le proaspăt, pentru fiecare sesiune.
- Derivă chei separate pentru fiecare sens.
- Șterge-le din memorie când sesiunea se termină.
- Nu le scrie în fișiere de jurnal (log-uri). Un log este un fișier unde programul își notează ce a făcut.

## Confirmarea cheilor

Confirmarea cheilor înseamnă: fiecare parte dovedește că a ajuns la aceleași chei ca cealaltă, fără să trimită cheile în clar.

Analogie: tu și prietenul ați ajuns, fiecare acasă, la aceeași culoare finală de vopsea. Ca să verificați, fiecare spune o frază cifrată cu acea culoare. Dacă fraza celuilalt se descifrează corect, știți că aveți aceeași culoare. Nimeni nu a arătat culoarea secretă în sine.

În practică, fiecare parte trimite un cod HMAC calculat peste datele strângerii de mână, folosind o cheie derivată special pentru confirmare. Dacă codul se potrivește, ambele părți au aceleași chei și au văzut aceleași mesaje de început. Dacă un impostor a modificat mesajele pe drum, codurile nu se mai potrivesc și conversația se oprește.

De ce contează? Fără confirmare, ai putea vorbi criptat, dar cu chei diferite sau cu o persoană diferită, și ai afla prea târziu, din erori ciudate sau din pagube.

Greșeală clasică: sari peste confirmare „pentru că oricum se decriptează”. Decriptarea reușită a primului mesaj nu dovedește tot ce trebuie, mai ales nu dovedește că ambele părți au văzut același început de protocol.

## Forward secrecy: trecutul rămâne închis

### Ce înseamnă numele

*Forward secrecy* înseamnă, tradus liber, „secret protejat în direcția viitorului”: dacă o cheie pe termen lung este furată mâine, conversațiile de ieri tot nu pot fi deschise.

Forma întărită se prescurtează PFS, de la *Perfect Forward Secrecy*, adică „secret perfect protejat în direcția viitorului”.

### Analogia simplă

Imaginează-ți că fiecare conversație e încuiată cu o cheie de hârtie, folosită o singură dată. După conversație, arzi cheia de hârtie. Chiar dacă mâine cineva îți fură seiful cu actele de identitate, nu mai poate deschide conversațiile vechi. Cheile lor nu mai există.

### Cum merge de fapt

1. Cheile pe termen lung servesc doar la autentificare: dovedesc cine ești, prin semnături.
2. Pentru fiecare sesiune, generezi o pereche de chei efemeră, de exemplu o pereche X25519 nouă. Efemer înseamnă „de scurtă durată, de unică folosință”.
3. Secretul comun al sesiunii vine din cheile efemere.
4. La final, ștergi cheile private efemere și cheile de sesiune.
5. Un atacator care a înregistrat traficul criptat și fură mai târziu cheia ta pe termen lung tot nu poate recalcula secretele sesiunilor vechi. Îi lipsesc cheile efemere, care au fost șterse.

Contrastul important: în schemele vechi, secretul sesiunii era criptat direct cu cheia publică pe termen lung a serverului. Dacă cheia privată a serverului era furată peste un an, toate sesiunile înregistrate puteau fi decriptate retroactiv. Asta este exact ce repară forward secrecy.

TLS modern cere, practic, schimb efemer de chei. De aceea, furtul unui certificat nu mai deschide trecutul.

### Limite și greșeli clasice

- Forward secrecy protejează trecutul, nu viitorul. Dacă cheia ta de identitate e furată, impostorul se poate da drept tine de acum înainte, până când cheia e revocată sau schimbată.
- Dacă nu ștergi cu adevărat cheile vechi, protecția e doar pe hârtie.
- Dacă dispozitivul e compromis în timpul conversației, atacatorul vede mesajele în clar, pe ecran. Niciun protocol nu repară un dispozitiv deja controlat de altcineva.

## E2E: criptare cap la cap

### Ce înseamnă numele

E2E vine de la *end-to-end*, adică „de la un capăt la celălalt”. Criptarea E2E înseamnă că mesajul este criptat pe dispozitivul expeditorului și decriptat numai pe dispozitivul destinatarului. Serverul din mijloc transportă doar text criptat, pe care nu-l poate citi.

### Analogia simplă

E ca o scrisoare într-un seif mic, încuiat. Poștașul cară seiful, dar nu are cheia. Nici poșta, ca instituție, nu are cheia. Numai prietenul tău, la celălalt capăt, poate deschide seiful.

Contrast: criptarea obișnuită spre server e ca o scrisoare trimisă într-un plic opac până la poștă, dar deschisă și citită la poștă, apoi repusă în alt plic. Te apără de oamenii de pe stradă, nu de poștă.

### Ce garantează și ce nu garantează E2E

Garantează, dacă protocolul e corect și cheile sunt verificate:

- serverul nu poate citi conținutul mesajelor;
- un atacator care fură baza de date a serverului obține text criptat, nu conversații.

Nu garantează automat:

- că vorbești cu persoana potrivită, dacă nu verifici cheile de identitate;
- că metadatele sunt ascunse. Metadatele sunt informații despre comunicare: cine cu cine vorbește, când, cât de des, de unde. Conținutul poate fi secret, dar tiparul comunicării poate vorbi mult.
- că dispozitivul celuilalt e curat. Dacă telefonul destinatarului e compromis, mesajul se citește acolo, după decriptare.

De aceea, aplicațiile serioase îți arată un cod de verificare sau un „număr de siguranță” pentru fiecare contact. Comparându-l pe alt canal, de exemplu față în față, te asiguri că cheia de identitate chiar e a prietenului tău.

## Double Ratchet: protocolul din Signal

### Ce înseamnă numele

*Double Ratchet* înseamnă „clichet dublu”. Un clichet este un mecanism care se mișcă într-un singur sens, ca roata dințată care nu dă înapoi. „Dublu” pentru că există două mecanisme de avansare, care lucrează împreună.

Signal este aplicația de mesagerie cunoscută pentru criptarea E2E implicită. Protocolul ei, numit Signal Protocol, este folosit, în variante, și de alte aplicații mari de mesagerie.

### Analogia simplă

Imaginează-ți un caiet de coduri care se rescrie singur. La fiecare mesaj, pagina folosită se rupe și se arde. Următorul mesaj folosește o pagină nouă, calculată din pagina anterioară, dar imposibil de întors înapoi.

Din când în când, tu și prietenul faceți o strângere nouă de mână, cu chei efemere proaspete. Asta „vindecă” conversația: chiar dacă cineva a aflat pagina de azi, după o strângere nouă de mână rămâne din nou pe dinafară.

### Cum merge de fapt, simplificat

1. La început, părțile stabilesc un secret inițial, folosind cheile lor de identitate și chei efemere.
2. Din secret se derivează o cheie rădăcină.
3. Fiecare mesaj primește propria lui cheie de mesaj, derivată printr-un lanț care avansează cu un singur sens. Asta e primul clichet: lanțul simetric.
4. Când o parte trimite un mesaj după ce a primit unul, se face un nou schimb efemer de chei. Din el se derivează o rădăcină nouă și lanțuri noi. Asta e al doilea clichet: schimbul de chei repetat.
5. Cheile de mesaj vechi se șterg după folosire.

Rezultatul combină două proprietăți valoroase:

- **Forward secrecy**: cheile furate azi nu deschid mesajele de ieri, pentru că cheile acelor mesaje au fost șterse.
- **Vindecare după compromitere**: după un nou schimb de chei curat, conversația devine din nou sigură, chiar dacă o stare anterioară a fost furată. În literatura de specialitate, asta se numește *post-compromise security*, adică „securitate după compromitere”.

În plus, protocolul tolerează mesaje sosite în altă ordine și mesaje pierdute pe drum, lucruri normale în mesageria reală.

### Când îl folosești și când nu

Folosești Double Ratchet, prin biblioteca oficială, când construiești mesagerie E2E serioasă.

Nu îl reimplementa singur, din articole, pentru producție. Este un protocol subtil; detaliile mici contează enorm.

Greșeală clasică: crezi că „am pus criptare pe mesaje” înseamnă automat același nivel cu Signal. Diferența stă în administrarea cheilor: rotire, ștergere, verificare de identitate, vindecare.

## Noise: un cadru pentru protocoale sigure

### Ce înseamnă numele

Noise, adică „zgomot” în engleză, este numele unui cadru de construire a protocoalelor. Un cadru, sau *framework*, este un set de piese gata făcute și reguli de asamblare, ca un set de construcție.

Noise nu este un singur protocol. Este o rețetă verificată din care îți asamblezi protocolul: schimb de chei, autentificare, criptare, confirmare, într-o ordine analizată de specialiști.

### Cum merge, simplificat

- Fiecare parte are, de obicei, o cheie statică pe termen lung, de exemplu X25519, care îi reprezintă identitatea. Static înseamnă „fix, neschimbat între sesiuni”.
- Pentru fiecare sesiune se generează chei efemere noi.
- Părțile își amestecă, pas cu pas, cheile efemere și statice, într-un tipar ales dinainte, numit *handshake pattern*, adică „tipar de strângere de mână”.
- Fiecare pas amestecă un nou secret comun în starea conversației și criptează următorul mesaj cu cheile derivate până atunci.
- La final, ambele părți au chei de sesiune separate pe sensuri și identitățile autentificate, conform tiparului ales.

Tipare diferite dau garanții diferite: unele autentifică ambele părți, altele doar una, altele ascund identitățile de ascultători. Alegi tiparul după nevoia concretă, nu după noroc.

### Când folosești Noise și când nu

Folosește Noise când construiești un protocol nou, între programe, și vrei piese analizate, nu invenții proprii.

Nu folosi Noise ca scuză să improvizezi restul: verificarea identităților, stocarea cheilor și ștergerea lor rămân responsabilitatea ta.

## WireGuard: tunel simplu, cu chei ca identități

WireGuard este un protocol modern pentru rețele private virtuale. O rețea privată virtuală este un tunel criptat prin internet, care face două rețele să pară una singură, locală.

Ideea centrală WireGuard este simplitatea:

- Fiecare dispozitiv are o pereche de chei X25519.
- Cheia publică este, practic, identitatea dispozitivului.
- Nu există nume de utilizator și parole în protocol. Dacă ai cheia privată pereche, ești tu.
- Strângerea de mână folosește tiparul Noise, cu chei efemere pentru fiecare sesiune.
- Cheile de sesiune se rotesc automat, la intervale scurte.
- Codul este intenționat mic, ca să poată fi verificat ușor.

Analogie: în loc de un paznic care verifică liste lungi de reguli, fiecare prieten are o cheie unică la poartă. Poarta se deschide numai pentru cheile cunoscute dinainte. Restul traficului este ignorat în tăcere.

Când folosești WireGuard: când vrei un tunel rapid și simplu între dispozitivele tale sau spre un server propriu.

Greșeli clasice:

- Trimiți cheia privată a unui dispozitiv altcuiva, „ca să se conecteze și el”. Atunci identitatea nu mai e a ta.
- Uiți că tunelul ascunde traficul de rețeaua locală, dar serverul de la capătul tunelului vede traficul ieșit din tunel. Încrederea se mută, nu dispare.

## PGP și GPG: criptare pentru fișiere și e-mail

### Ce înseamnă numele

PGP vine de la *Pretty Good Privacy*, adică „confidențialitate destul de bună”. Numele e o glumă modestă: sistemul este, de fapt, puternic. A fost creat în 1991, pentru e-mail și fișiere.

GPG vine de la *GNU Privacy Guard*, adică „gardianul de confidențialitate GNU”. GNU este numele unui proiect mare de programe libere. GPG este implementarea liberă și gratuită a standardului PGP. Standardul deschis se numește OpenPGP.

### Cum merge

1. Îți generezi o pereche de chei pe termen lung.
2. Publici cheia publică, ca oricine să-ți poată cripta mesaje.
3. Păstrezi cheia privată protejată cu o frază de acces. O frază de acces este o parolă lungă, din mai multe cuvinte.
4. Cine îți scrie criptează o cheie de sesiune cu cheia ta publică și mesajul cu cheia de sesiune. Procedeul hibrid, din nou.
5. Tu decriptezi cu cheia privată.
6. Pentru semnături, semnezi cu cheia privată; ceilalți verifică cu cheia publică.

Particularitatea PGP: încrederea nu vine de la un CA central, ca la certificatele web. Vine dintr-o „rețea de încredere”: oamenii își semnează cheile unii altora, după ce și-au verificat identitatea, de exemplu față în față. Dacă ai încredere în cineva care a semnat cheia altcuiva, poți avea, treptat, încredere și în acea cheie.

### Când folosești și când nu

Folosește PGP/GPG când:

- criptezi fișiere pentru păstrare sau trimitere;
- semnezi fișiere, de exemplu pachete de programe;
- comunici prin e-mail cu cineva care folosește deja PGP.

Nu te aștepta ca PGP să ascundă metadatele e-mailului. Expeditorul, destinatarul, subiectul și momentul trimiterii pot rămâne vizibile, chiar dacă conținutul e criptat. Și nu te aștepta la forward secrecy în folosirea clasică: dacă cheia privată pe termen lung e furată, mesajele vechi criptate pentru ea pot fi deschise.

Greșeli clasice:

- Publici cheia, dar nu verifici niciodată amprenta cheii celuilalt. Amprenta este un șir scurt derivat din cheia publică, folosit pentru comparare umană.
- Pierzi cheia privată și fraza de acces. Atunci datele criptate sunt pierdute definitiv. Nu există „am uitat parola” la criptarea adevărată.

## SSH: chei pentru administrarea serverelor

### Ce înseamnă numele

SSH vine de la *Secure Shell*, adică „terminal securizat”. Un *shell* este programul prin care dai comenzi unui calculator, de obicei prin text. SSH îți dă un terminal la distanță, criptat și autentificat, plus transfer de fișiere și tuneluri.

### Cum merge autentificarea cu chei

1. Îți generezi o pereche de chei pe calculatorul tău. Azi, alegerea obișnuită este Ed25519 (semnătura modernă pe curbă Edwards, explicată în capitolul anterior).
2. Pui cheia publică pe server, într-un fișier de chei autorizate.
3. Cheia privată rămâne la tine, protejată cu frază de acces.
4. La conectare, serverul îți trimite o provocare. O provocare este un mesaj aleatoriu de semnat.
5. Calculatorul tău semnează provocarea cu cheia privată. Cheia privată nu părăsește niciodată calculatorul tău.
6. Serverul verifică semnătura cu cheia publică autorizată.
7. Dacă semnătura e bună, ești lăsat înăuntru.
8. Sesiunea propriu-zisă este criptată cu chei de sesiune efemere, stabilite printr-un schimb de chei autentificat.

În plus, serverul are propria lui pereche de chei, de gazdă. La prima conectare, clientul îți arată amprenta cheii serverului și te întreabă dacă ai încredere. Dacă mai târziu amprenta se schimbă brusc, clientul te avertizează tare. Acel avertisment poate însemna un impostor la mijloc. Nu îl ignora și nu șterge avertismentul reflex.

### Când folosești chei SSH și când nu

Folosește chei SSH aproape mereu, în locul parolelor, pentru administrarea serverelor. Cheile sunt mai lungi, mai aleatorii și nu se ghicesc.

Greșeli clasice:

- Aceeași cheie privată copiată pe toate calculatoarele. Mai bine: câte o cheie pentru fiecare dispozitiv. Dacă pierzi un dispozitiv, revoci doar cheia lui.
- Cheie privată fără frază de acces, pe un laptop furabil.
- Acceptarea oarbă a amprentei serverului la prima conectare, fără verificare pe alt canal, când miza e mare.

## Rezumat rapid

| Concept | O frază |
|---|---|
| KDF | cuptorul care transformă un secret brut în chei curate |
| HKDF | KDF standard, în doi pași: extragere și expandare |
| Cheie de sesiune | brățară temporară, valabilă o singură conversație |
| Confirmarea cheilor | dovada că ambele părți au aceleași chei |
| Forward secrecy | furtul de mâine nu deschide conversațiile de ieri |
| E2E | numai capetele pot citi; serverul cară seiful încuiat |
| Double Ratchet | chei noi la fiecare mesaj, cu vindecare după compromitere |
| Noise | set de piese analizate pentru protocoale noi |
| WireGuard | tunel simplu, unde cheia publică e identitatea |
| PGP/GPG | criptare și semnături pentru fișiere și e-mail |
| SSH | terminal la distanță, autentificat cu chei |

## Exercițiu scurt

Fără să cauți soluția, răspunde în scris, cu cuvintele tale:

1. Un atacator înregistrează traficul tău criptat timp de un an. Apoi fură cheia privată pe termen lung a serverului. În ce condiții poate citi traficul vechi și în ce condiții nu?
2. O aplicație spune „criptare E2E”, dar nu îți arată niciun cod de verificare pentru contacte. Ce îți lipsește ca să ai încredere deplină?
3. De ce derivi chei separate pentru cele două sensuri ale unei conversații, în loc să folosești o singură cheie?
