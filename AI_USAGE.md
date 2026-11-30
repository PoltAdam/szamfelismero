# AI-használat

### 1. Junie prompt:
Egy kétnapos egyetemi Python-beadandót készítek: kézzel írott
számjegyek felismerése 0–9 között. A jelenlegi PyCharm-projektben
hozd létre a tényleges fájlokat. Most CSAK a tanítást és kiértékelést
készítsd el; felületet még ne.

Az órai labor MNIST + SGDClassifier, fő példája az 5 vs. nem 5.
Ne használd a labor kódját, az MNIST-et vagy az SGDClassifiert.

- Használd a sklearn.datasets.load_digits adathalmazt.
- Készíts 80/20-as, rétegzett felosztást (stratify=y, random_state=42).
  Mindkét modell ugyanazt a felosztást kapja.
- Taníts KNeighborsClassifier(n_neighbors=3) és SVC() modelleket
  kizárólag a tanítóhalmazon. A teszten ne hangolj paramétert.
- Írd ki mindkét modell tesztpontosságát és macro F1-értékét.
  Mentsd a ténylegesen mért eredményeket a results/ mappába.
- A demó modellje előre rögzítve a kNN. Ehhez ments 10×10-es
  tévesztési mátrixot PNG-be, magyar tengelyfeliratokkal.
- Mentsd a tanított kNN modellt joblibbal a projekt gyökerébe.
  A fájl újragenerálható legyen, és kerüljön a .gitignore-ba.
- Ments egy teszthalmazból vett demóképet a valódi címkéjével együtt.
- Hozd létre: train.py, requirements.txt, README.md, AI_USAGE.md,
  .gitignore. A kód legyen rövid, néhány beszédes nevű függvénnyel.
  Ne legyen notebook, saját osztályhierarchia vagy külön csomagstruktúra.
- A README-be írj pontos futtatási parancsot. Az AI_USAGE.md-be
  jegyezd fel ezt a feladatot és azt, mit generáltál. Hagyd üresen,
  mit ellenőriztem vagy módosítottam én; azt magam töltöm ki.

Futtasd a train.py-t, ha lehetséges. A végén írd le a tényleges
eredményeket, és közérthetően magyarázd el a felosztást, a kNN-t
és a tévesztési mátrixot. Ne találj ki mérési eredményt.
Ne commitolj és ne pusholj.

### 2. Junie prompt:
Készíts egy rövid predict.py fájlt a saját számjegyképeim kipróbálásához.
A meglévő train.py-t és a modellt ne módosítsd, ne taníts újra.

- Induláskor egyszer töltsd be a projekt saját knn_model.joblib fájlját.
  Ha nincs meg, jelezd, hogy először a train.py-t kell futtatni.
- Ciklusban kérj be egy PNG-fájlútvonalat. A relatív útvonal és az
  idézőjelek közé tett Windows-útvonal is működjön. Üres Enterre lépj ki.
- Pillow-val dolgozd fel a fehér hátterű, fekete számjegyet:
  szürkeárnyalat, invertálás, a számjegy körbevágása, aránytartó
  átméretezés és középre helyezés 8×8-as fekete képen.
  Skálázd az intenzitásokat 0–16-ra, és adj a modellnek (1, 64) alakú tömböt.
- Írd ki a fájl nevét és a modell tippjét. Ha a kép üres, nem létezik
  vagy nem olvasható, jelezd a hibát, majd kérd be a következő képet.
- A Pillow legyen benne a requirements.txt-ben. A README-be írd bele
  a futtatást, az AI_USAGE.md-be ezt a feladatot. Ne commitolj és ne pusholj.

### 3. Junie prompt:
Bővítsd a meglévő train.py és predict.py fájlokat. Minden saját
PNG-re szeretném látni a kNN és az SVC tippjét és a hozzájuk
tartozó százalékot. Ne hozz létre új Python-fájlt.

train.py:
- Tartsd meg a meglévő 80/20-as rétegzett felosztást, a kNN-t,
  a mérőszámokat és az ábrákat.
- Az SVC-t úgy tanítsd, hogy tudjon predict_proba becslést adni.
  Ha a telepített scikit-learn verzió támogatja, használd az
  SVC(probability=True, random_state=42) beállítást.
  A valószínűségi becsléshez is csak tanítóadatot használj.
- Mentsd az SVC-modellt svc_model.joblib néven. A generált
  modellfájl kerüljön a .gitignore-ba.

predict.py:
- Induláskor egyszer töltsd be mindkét helyi modellt.
  Ha valamelyik hiányzik, írd ki, hogy futtassam a train.py-t.
- Maradjon a meglévő interaktív képbekérés és hibakezelés.
  Képenként csak egyszer végezd el az előfeldolgozást.
- Mindkét tippet a modell predict() metódusával kérd le.
  A kiírt százalék a modell predict_proba() eredményéből
  pontosan a kiírt tipphez tartozó érték legyen; az oszlopot
  a model.classes_ alapján keresd meg. Ne egyszerűen a
  legnagyobb valószínűséget rendeld a tipphez.
- A kNN-nél a címke legyen „szavazati arány”, az SVC-nél
  „becsült valószínűség”. Ha eltérnek a tippek, jelezd.
- Futtasd le a tanítást és próbáld ki legalább két saját PNG-vel.
  Írd le a tényleges kimenetet. Frissítsd a README.md-t és
  az AI_USAGE.md-t. Ne commitolj és ne pusholj.

### 4. Junie prompt:
Készíts működő, helyben futtatható webfelületet a meglévő Python
számjegyfelismerő projektemhez. A mellékelt kép elrendezési vázlat,
nem méretarányos terv. A panelek helyét és szerepét kövesd, ne a
képen látható méreteket, vastag kereteket vagy pontos színeket.

Először nézd át a train.py, predict.py és requirements.txt fájlokat,
a meglévő modellfájlokat, a results/metrics.csv-t és a sajat_szamok
mappát. Utána valósítsd meg a felületet, ne csak tervet írj.

1. A meglévő programlogika megőrzése

- Ne változtass a tanítóadatokon, a felosztáson, a modelleken,
  a paramétereken vagy a mérőszámok számításán. Ne készíts új
  adathalmazt, és ne tanítsd újra a modelleket a webapp indításakor.
- A webapp a meglévő helyi knn_model.joblib és svc_model.joblib
  fájlokat használja. Ha hiányoznak, jelezze magyarul, hogy előbb
  a train.py-t kell futtatni.
- A webapp ugyanazt az előfeldolgozást és predikciós logikát
  használja, mint a terminálos predict.py. Ha szükséges, emeld ki
  az érintett függvényeket egy közös modulba változatlan működéssel.
  Ne másold le vagy írd újra más algoritmussal az előfeldolgozást.
- A terminálos predict.py továbbra is legyen önállóan futtatható,
  a meglévő interaktív működésével és hibakezelésével.
- A modell tippje továbbra is a predict() eredménye legyen.
  A százalék a kiírt számjegyhez tartozzon a predict_proba()
  és classes_ alapján, ne egyszerűen a legnagyobb valószínűség legyen.

2. Elrendezés és megjelenés

- Minimalista, magyar nyelvű felület. Használj törtfehér, szürke
  és sötétszürke árnyalatokat, vékony kereteket, szögletes paneleket
  és gombokat. Ne legyenek élénk színek, színátmenetek vagy lekerekített
  kártyák. Csak a kapcsoló állapotjelzője legyen tompa piros/zöld.
- Asztali nézetben bal felül legyen a nagy fehér rajzfelület,
  alatta egy sorban: Folyamatos felismerés, Törlés, Felismerés.
- Jobb felül legyen rövid „Használati útmutató”, alatta a két
  példagomb: „Példa 1” és „Példa 2”. Alattuk legyen a „Modellek
  és teszteredmények” panel.
- Az alsó sorban balra legyen az előfeldolgozott kép, jobbra
  az eredmények. Keskeny ablakban a panelek törhessenek egymás
  alá; a gombok és feliratok ne lógjanak le.
- A „Modellek és teszteredmények” panel mutassa az adathalmaz
  nevét (scikit-learn Digits), valamint a kNN és az SVC beépített
  teszthalmazon mért pontosságát. Az értékeket lehetőleg a meglévő
  results/metrics.csv-ből olvasd be. Ne jeleníts meg tévesztési
  mátrixot; a meglévő fájlt ettől még ne töröld.

3. Rajzfelület és példák

- A rajzfelület fehér legyen, a rajz vonala fekete. Üres állapotban
  középen jelenjen meg: „Rajzfelület” és „Rajzolj egy számjegyet
  0 és 9 között.” Az első vonás megkezdésekor a felirat tűnjön el.
  A felirat csak vizuális fedőréteg legyen: soha ne kerüljön a
  modelleknek elküldött képbe.
- A „Példa 1” a meglévő sajat_szamok/sajat_1.png-t, a „Példa 2”
  a sajat_szamok/sajat_2.png-t töltse be magára a rajzfelületre,
  az előző rajz helyére. Ne csak külön képként jelenjenek meg.
- A példagomb megnyomásakor azonnal fusson le ugyanaz a felismerési
  folyamat, mint a kézi rajznál, akkor is, ha a folyamatos mód ki van
  kapcsolva. Ne kelljen külön megnyomni a Felismerés gombot.
  Ne égesd be a példák tippjeit: a modellek számolják ki őket.

4. Felismerés, kapcsoló és törlés

- A „Folyamatos felismerés” kapcsoló alapból legyen kikapcsolva.
  Kikapcsolva tompa piros, bekapcsolva tompa zöld jelzőt mutasson.
  A szín mellett szöveggel is legyen egyértelmű: „Ki” vagy „Be”.
- Bekapcsolt módban, ha a vászon nem üres, 500 ms-onként az
  aktuális vászonképből kérj felismerést, akkor is, ha még tart
  az ecsetvonás. Így a félkész számjegy tippjei is láthatók.
  A vászon közben maradjon szerkeszthető. Ne indíts párhuzamosan
  felhalmozódó kéréseket: ha az előző még fut, hagyd ki az adott
  ütemet. Kikapcsoláskor állítsd le az automatikus kéréseket.
- A „Felismerés” gomb csak kikapcsolt folyamatos módban és nem üres
  vászonnál legyen aktív. Egy kattintás egy felismerést indítson.
  Üres vásznat se kézi, se automatikus módban ne küldj a modelleknek.
- A „Törlés” ürítse a vásznat, állítsa vissza a vászon feliratát,
  és törölje az előfeldolgozott képet, mindkét tippet és mindkét
  százalékot. A kapcsoló maradjon az aktuális állásában, de üres
  vászonnál ne fusson felismerés. Egy törlés előtt indított kérés
  késői válasza ne hozhassa vissza a régi eredményeket.
- Oldalfrissítés után legyen üres a vászon, az előnézet és az
  eredménymező, a kapcsoló pedig legyen újra kikapcsolva.
  Ne tárold a rajzot vagy a tippeket böngészőben.

5. Előnézet és eredmények

- Nagyítva, éles pixelhatárokkal jelenítsd meg a tényleges
  8×8-as képet, amelyből a két modell bemenete készült.
  Felirat: „Ezt látja mindkét modell.”
- Egy felismerésnél egyszer dolgozd fel a képet. Az előnézet és
  a két tipp ugyanabból a vászonképből származzon, együtt frissüljön.
- A két számjegytipp jól látható legyen. A kNN mellett
  „Szavazati arány”, az SVC mellett „Becsült valószínűség”
  szerepeljen. Üres állapotban jelenjen meg gondolatjel,
  ne 0 és ne 0%.
- A webfelületen ne jelenjen meg külön üzenet arról, hogy a
  két modell tippje egyezik-e. A terminálos működést ne változtasd meg.

6. Megvalósítás és ellenőrzés

- Tartsd kompaktan a projektet. A meglévő technológiát használd,
  ha alkalmas stabil rajzvászonra és 500 ms-os frissítésre.
  Ha nincs még webes megoldás, válassz egyszerű, helyben indítható
  Python-webappot és böngészős vásznat. Ne adj hozzá adatbázist,
  külön frontend buildrendszert vagy bonyolult architektúrát.
- Ellenőrizd mindkét példagombot, a kézi felismerést, a folyamatos
  módot rajzolás közben, a törlést folyamatban lévő kérésnél, az
  oldalfrissítést és a terminálos predict.py változatlan működését.
  Ugyanazt a két eredeti PNG-t a weben és a terminálban is ellenőrizd:
  ne változzon a tipp vagy a kijelzett százalék csak a felület miatt.
- Frissítsd a README.md-t a pontos Windows/PyCharm indítóparanccsal
  és a helyi címmel, a requirements.txt-t az új függőségekkel,
  az AI_USAGE.md-t pedig röviden ezzel a feladattal.
- A végén sorold fel a módosított fájlokat, a futtatás módját,
  mit teszteltél ténylegesen, és mi maradt kézi ellenőrzésre.
  Ne commitolj és ne pusholj.

## Feladat

AI segítségével készült egyetemi Python-beadandó tanító- és kiértékelő része
kézzel írott 0–9 számjegyek felismerésére. A feladat a `load_digits` adathalmaz,
a rögzített rétegzett 80/20-as felosztás, a kNN és SVC összehasonlítása, a
mért eredmények mentése, valamint a kNN-hez tartozó modell és ábrák elkészítése
volt. MNIST-et és `SGDClassifier`-t nem használtam.

## AI által létrehozott fájlok

- `train.py`
- `predict.py`
- `recognition.py`
- `app.py`
- `templates/index.html`
- `static/style.css`
- `static/app.js`
- `requirements.txt`
- `README.md`
- `AI_USAGE.md`
- `.gitignore`

## Saját ellenőrzésem és módosításaim 

### 1.commit:
- Kézzel futtattam a train.py-t sikeresen lefutott.

### 2.commit:
- Létrehoztam a sajat_szamok könyvtárat és feltöltöttem saját számokkal.
- Kézzel futtattam a predict.py-t sikeresen elindul. 
- sajat_2.png-re 7-et, sajat_9.png-re 5-öt predictel, a többit jól tippeli.
- Helytelen fileformátumra és elérési útvonalra hibát dob és újat kér.
- Üres elérési útra kilép.

### 3.commit:
- leteszetltem az összes képet a sajat_szamok könyvtárban.
- kiírja mind a két modell tippjét és a válasz "magabiztosságát" is.
- kNN modell: 7/10 pontos tipp a saját számaimra.
- SVC modell: 8/10 pontos tipp a saját számaimra.

### 4.commit:
- Leteszteltem a weboltal összesz funkcióját, úgy működnek ahogy szeretném.
- Kézzel finomítottam a ceruza méretét az oldalon.

### 5.commit:
- Leteszteltem a githubra feltöltött file-ok használhatóságát.
- Pontosítottam a README.md-ben szereplő utasításokat.
- Dokumentációt rendezettebé tettem.