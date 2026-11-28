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

## Feladat

AI segítségével készült egyetemi Python-beadandó tanító- és kiértékelő része
kézzel írott 0–9 számjegyek felismerésére. A feladat a `load_digits` adathalmaz,
a rögzített rétegzett 80/20-as felosztás, a kNN és SVC összehasonlítása, a
mért eredmények mentése, valamint a kNN-hez tartozó modell és ábrák elkészítése
volt. MNIST-et és `SGDClassifier`-t nem használtam.

## AI által létrehozott fájlok

- `train.py`
- `requirements.txt`
- `README.md`
- `AI_USAGE.md`
- `.gitignore`

## Saját ellenőrzésem vagy módosításaim (kitöltendő)

Kézzel futtattam a train.py-t sikeresen lefutott.

