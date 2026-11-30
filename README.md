# Kézzel írott számjegyek felismerése

A program a `sklearn.datasets.load_digits` adathalmaz 0–9 közötti számjegyeit
ismeri fel. A tanító- és teszthalmaz közös, rétegzett 80/20-as felosztásból
készül (`random_state=42`), így a két modell pontosan ugyanazokat az adatokat
kapja. A `KNeighborsClassifier(n_neighbors=3)` és a
`SVC(probability=True, random_state=42)` csak a tanítóhalmazon tanul; a
teszthalmazt kizárólag kiértékelésre használjuk.

## Futtatás Windows PowerShellben

A projekt gyökeréből futtasd:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe train.py
```

## Helyi webfelület

A projekt gyökeréből futtasd:

```powershell
.\.venv\Scripts\python.exe app.py
```

Ezután nyisd meg a `http://127.0.0.1:5000` címet. A webapp nem tanít modellt;
ha valamelyik modellfájl hiányzik, előbb futtasd a `train.py`-t. A folyamatos
mód fél másodpercenként frissít, a példagombok pedig azonnal felismerik a
`sajat_szamok/sajat_1.png` és `sajat_szamok/sajat_2.png` fájlokat.

## Helyi terminálfelület 

A projekt gyökeréből futtasd:

```powershell
.\.venv\Scripts\python.exe predict.py
```

A `predict.py` induláskor egyszer betölti a projekt gyökerében lévő modelleket, ha bármelyik hiányzik,
előbb futtasd a `train.py`-t parancsot. A program ciklusban PNG-fájl
útvonalát kéri: a projekt gyökeréhez viszonyított relatív útvonalat vagy
idézőjelek közé tett Windows-útvonalat is megadhatsz. Üres Enterrel
kiléphetsz. A kép legyen fehér hátterű, fekete számjeggyel


## Kimenetek

- A terminálon és a `results/metrics.csv` fájlban mindkét modell tényleges
  tesztpontossága és macro F1-értéke jelenik meg.
- A `results/knn_confusion_matrix.png` a kNN 10×10-es tévesztési mátrixa.
- A `results/demo_sample_true_label_<címke>.png` a teszthalmaz első mintáját
  mutatja, a kép címében annak valódi címkéjével.
- A `knn_model.joblib` és a `svc_model.joblib` a betanított modellek, amelyeket
  a szkript minden futtatáskor újragenerál. Mindkét fájlt a `.gitignore`
  kizárja.


## Működés
#### Előfeldolgozás
A szkript egyszer szürkeárnyalatossá alakítja a bevitt png file-t, invertálja, körbevágja és aránytartóan 8×8-as
képre méretezi, majd a 0–16-os intenzitástartományban mindkét modellnek
átadja. 
#### Adatfeldolgozás
A kapott 8×8-as képeket a modellek kiértékelik.
#### megjelenítés
Modellként kiírja a tippet és a hozzá tartozó becslést: a kNN-nél a
szavazati arányt, az SVC-nél a becsült valószínűséget. 