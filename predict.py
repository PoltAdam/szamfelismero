from pathlib import Path
import sys

import joblib
import numpy as np
from PIL import Image, ImageOps


PROJECT_ROOT = Path(__file__).resolve().parent
KNN_MODEL_PATH = PROJECT_ROOT / "knn_model.joblib"
SVC_MODEL_PATH = PROJECT_ROOT / "svc_model.joblib"


def prepare_image(image_path):
    with Image.open(image_path) as source_image:
        if source_image.format != "PNG":
            raise ValueError("A megadott fájl nem PNG-formátumú.")
        digit = ImageOps.invert(source_image.convert("L"))

    bounds = digit.getbbox()
    if bounds is None:
        raise ValueError("Nem található számjegy a képen; a kép üres vagy fehér.")

    cropped = digit.crop(bounds)
    resized = ImageOps.contain(
        cropped, (8, 8), method=Image.Resampling.LANCZOS
    )
    centered = Image.new("L", (8, 8), 0)
    position = ((8 - resized.width) // 2, (8 - resized.height) // 2)
    centered.paste(resized, position)

    pixels = np.asarray(centered, dtype=np.float32).reshape(1, 64)
    return pixels * (16.0 / 255.0)


def probability_for_prediction(model, image, prediction):
    class_index = np.flatnonzero(model.classes_ == prediction)[0]
    return model.predict_proba(image)[0, class_index]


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