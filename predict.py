from pathlib import Path

import joblib
import numpy as np
from PIL import Image, ImageOps


PROJECT_ROOT = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_ROOT / "knn_model.joblib"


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


def main():
    if not MODEL_PATH.is_file():
        print("Nem található a knn_model.joblib. Először futtasd a train.py-t.")
        return

    try:
        model = joblib.load(MODEL_PATH)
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
            prediction = model.predict(image)[0]
            print(f"{image_path.name}: a modell tippje: {prediction}")
        except (OSError, ValueError, Image.DecompressionBombError) as error:
            print(f"{image_path.name}: nem sikerült feldolgozni a képet: {error}")


if __name__ == "__main__":
    main()