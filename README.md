# Kézzel írott számjegyek felismerése

A program a `sklearn.datasets.load_digits` adathalmaz 0–9 közötti számjegyeit
ismeri fel. A tanító- és teszthalmaz közös, rétegzett 80/20-as felosztásból
készül (`random_state=42`), így a két modell pontosan ugyanazokat az adatokat
kapja. A `KNeighborsClassifier(n_neighbors=3)` és az alapbeállítású `SVC()`
csak a tanítóhalmazon tanul; a teszthalmazt kizárólag kiértékelésre használjuk.

## Futtatás Windows PowerShellben

A projekt gyökeréből futtasd:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python train.py
```

## Kimenetek

- A terminálon és a `results/metrics.csv` fájlban mindkét modell tényleges
  tesztpontossága és macro F1-értéke jelenik meg.
- A `results/knn_confusion_matrix.png` a kNN 10×10-es tévesztési mátrixa.
- A `results/demo_sample_true_label_<címke>.png` a teszthalmaz első mintáját
  mutatja, a kép címében annak valódi címkéjével.
- A `knn_model.joblib` a betanított kNN-modell, amelyet a szkript minden
  futtatáskor újragenerál. Ezt a fájlt a `.gitignore` kizárja.

## A kiértékelés röviden

A rétegzett felosztás megőrzi a számjegyosztályok arányát mindkét részhalmazban.
A kNN minden tesztképet a tanítóképek közül kiválasztott három legközelebbi
szomszéd címkéje alapján sorol be. A tévesztési mátrix sorai a valódi, oszlopai
a becsült számjegyeket jelölik; az átlóban a helyes felismerések vannak, az
átlón kívüli cellák pedig a két számjegy közötti tévesztéseket mutatják.