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
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python train.py
python predict.py
```

## Helyi webfelület

A két meglévő modellt használó felület indítása a projekt gyökeréből, PyCharm
termináljában vagy PowerShellben:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Ezután nyisd meg a `http://127.0.0.1:5000` címet. A webapp nem tanít modellt;
ha valamelyik modellfájl hiányzik, előbb futtasd a `train.py`-t. A folyamatos
mód fél másodpercenként frissít, a példagombok pedig azonnal felismerik a
`sajat_szamok/sajat_1.png` és `sajat_szamok/sajat_2.png` fájlokat.

## Saját számjegyképek felismerése

A `predict.py` induláskor egyszer betölti a projekt gyökerében lévő
`knn_model.joblib` és `svc_model.joblib` modelleket; ha bármelyik hiányzik,
előbb futtasd a `python train.py` parancsot. A program ciklusban PNG-fájl
útvonalát kéri: a projekt gyökeréhez viszonyított relatív útvonalat vagy
idézőjelek közé tett Windows-útvonalat is megadhatsz. Üres Enterrel
kiléphetsz. A kép legyen fehér hátterű, fekete számjeggyel; a szkript egyszer
szürkeárnyalatossá alakítja, invertálja, körbevágja és aránytartóan 8×8-as
képre méretezi, majd a 0–16-os intenzitástartományban mindkét modellnek
átadja. Modellként kiírja a tippet és a hozzá tartozó becslést: a kNN-nél a
szavazati arányt, az SVC-nél a becsült valószínűséget. Az utóbbiak pontosan a
`predict()` által adott címke `predict_proba()` oszlopából származnak. Eltérő
tippek esetén erre külön figyelmeztet. Sikertelen vagy üres képnél
hibaüzenetet ír ki, és folytatja a bemenetkérést.

## Kimenetek

- A terminálon és a `results/metrics.csv` fájlban mindkét modell tényleges
  tesztpontossága és macro F1-értéke jelenik meg.
- A `results/knn_confusion_matrix.png` a kNN 10×10-es tévesztési mátrixa.
- A `results/demo_sample_true_label_<címke>.png` a teszthalmaz első mintáját
  mutatja, a kép címében annak valódi címkéjével.
- A `knn_model.joblib` és a `svc_model.joblib` a betanított modellek, amelyeket
  a szkript minden futtatáskor újragenerál. Mindkét fájlt a `.gitignore`
  kizárja.

## A kiértékelés röviden

A rétegzett felosztás megőrzi a számjegyosztályok arányát mindkét részhalmazban.
A kNN minden tesztképet a tanítóképek közül kiválasztott három legközelebbi
szomszéd címkéje alapján sorol be. A tévesztési mátrix sorai a valódi, oszlopai
a becsült számjegyeket jelölik; az átlóban a helyes felismerések vannak, az
átlón kívüli cellák pedig a két számjegy közötti tévesztéseket mutatják.