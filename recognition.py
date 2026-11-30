import numpy as np
from PIL import Image, ImageOps


def prepare_image(image_source):
    with Image.open(image_source) as source_image:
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