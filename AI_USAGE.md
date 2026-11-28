# AI-használat

1. Junie prompt:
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

2. Junie prompt:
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

3. Junie prompt:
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

## Feladat

AI segítségével készült egyetemi Python-beadandó tanító- és kiértékelő része
kézzel írott 0–9 számjegyek felismerésére. A feladat a `load_digits` adathalmaz,
a rögzített rétegzett 80/20-as felosztás, a kNN és SVC összehasonlítása, a
mért eredmények mentése, valamint a kNN-hez tartozó modell és ábrák elkészítése
volt. MNIST-et és `SGDClassifier`-t nem használtam.

## AI által létrehozott fájlok

- `train.py`
- `predict.py`
- `requirements.txt`
- `README.md`
- `AI_USAGE.md`
- `.gitignore`

## Saját ellenőrzésem vagy módosításaim 

1. prompt után:
- Kézzel futtattam a train.py-t sikeresen lefutott.

2. prompt után:
- Létrehoztam a sajat_szamok könyvtárat és feltöltöttem saját számokkal.
- Kézzel futtattam a predict.py-t sikeresen elindul. 
- sajat_2.png-re 7-et, sajat_9.png-re 5-öt predictel, a többit jól tippeli.
- Helytelen fileformátumra és elérési útvonalra hibát dob és újat kér.
- Üres elérési útra kilép.

3. prompt után:
- leteszetltem az összes képet a sajat_szamok könyvtárban.
- kiírja mind a két modell tippjét és a válasz "magabiztosságát" is.
- kNN modell: 7/10 pontos tipp a saját számaimra.
- SVC modell: 8/10 pontos tipp a saját számaimra.