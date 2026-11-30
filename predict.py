from pathlib import Path
import sys

import joblib
from PIL import Image

from recognition import prepare_image, probability_for_prediction


PROJECT_ROOT = Path(__file__).resolve().parent
KNN_MODEL_PATH = PROJECT_ROOT / "knn_model.joblib"
SVC_MODEL_PATH = PROJECT_ROOT / "svc_model.joblib"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if not KNN_MODEL_PATH.is_file() or not SVC_MODEL_PATH.is_file():
        print("Hiányzik valamelyik modell. Először futtasd a train.py-t.")
        return

    try:
        knn_model = joblib.load(KNN_MODEL_PATH)
        svc_model = joblib.load(SVC_MODEL_PATH)
    except (OSError, EOFError, ValueError) as error:
        print(f"A modell betöltése nem sikerült: {error}")
        return

    while True:
        entered_path = input("PNG-fájl útvonala (üres Enter = kilépés): ").strip()
        if not entered_path:
            print("Kilépés.")
            break

        if (
            len(entered_path) >= 2
            and entered_path[0] == entered_path[-1]
            and entered_path[0] in ("'", '"')
        ):
            entered_path = entered_path[1:-1].strip()
        if not entered_path:
            print("Hiba: üres fájlútvonal.")
            continue

        image_path = Path(entered_path).expanduser()
        if not image_path.is_absolute():
            image_path = PROJECT_ROOT / image_path

        try:
            image = prepare_image(image_path)
            knn_prediction = knn_model.predict(image)[0]
            svc_prediction = svc_model.predict(image)[0]
            knn_probability = probability_for_prediction(
                knn_model, image, knn_prediction
            )
            svc_probability = probability_for_prediction(
                svc_model, image, svc_prediction
            )
            print(
                f"{image_path.name}: kNN tippje: {knn_prediction}, "
                f"szavazati arány: {knn_probability:.1%}"
            )
            print(
                f"{image_path.name}: SVC tippje: {svc_prediction}, "
                f"becsült valószínűség: {svc_probability:.1%}"
            )
            if knn_prediction != svc_prediction:
                print("Figyelem: a két modell tippje eltér.")
        except (OSError, ValueError, Image.DecompressionBombError) as error:
            print(f"{image_path.name}: nem sikerült feldolgozni a képet: {error}")


if __name__ == "__main__":
    main()