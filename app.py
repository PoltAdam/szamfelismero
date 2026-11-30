import csv
from io import BytesIO
from pathlib import Path

import joblib
from flask import Flask, jsonify, render_template, request, send_file
from PIL import Image

from recognition import prepare_image, probability_for_prediction


PROJECT_ROOT = Path(__file__).resolve().parent
RESULTS_PATH = PROJECT_ROOT / "results" / "metrics.csv"
MODEL_PATHS = {
    "kNN": PROJECT_ROOT / "knn_model.joblib",
    "SVC": PROJECT_ROOT / "svc_model.joblib",
}
EXAMPLE_PATHS = {
    1: PROJECT_ROOT / "sajat_szamok" / "sajat_1.png",
    2: PROJECT_ROOT / "sajat_szamok" / "sajat_2.png",
}


def load_models():
    missing = [path.name for path in MODEL_PATHS.values() if not path.is_file()]
    if missing:
        return None, None, "Hiányzik valamelyik modell. Először futtasd a train.py-t."

    try:
        return (
            joblib.load(MODEL_PATHS["kNN"]),
            joblib.load(MODEL_PATHS["SVC"]),
            None,
        )
    except Exception:
        return None, None, "A helyi modelleket nem sikerült betölteni. Ellenőrizd a modellfájlokat."


def load_metrics():
    metrics = {}
    try:
        with RESULTS_PATH.open(newline="", encoding="utf-8") as metrics_file:
            for row in csv.DictReader(metrics_file):
                metrics[row["model"]] = float(row["accuracy"])
    except (OSError, KeyError, ValueError):
        return {}
    return metrics


knn_model, svc_model, model_error = load_models()
metrics = load_metrics()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


@app.get("/")
def home():
    return render_template(
        "index.html", model_error=model_error, metrics=metrics
    )


@app.get("/examples/<int:example_id>")
def get_example(example_id):
    example_path = EXAMPLE_PATHS.get(example_id)
    if example_path is None or not example_path.is_file():
        return jsonify(error="A kért példa nem található."), 404
    return send_file(example_path, mimetype="image/png", conditional=True)


@app.post("/api/predict")
def predict():
    if model_error:
        return jsonify(error=model_error), 503
    image_bytes = request.get_data(cache=False)
    if not image_bytes:
        return jsonify(error="Nem érkezett kép."), 400

    try:
        image = prepare_image(BytesIO(image_bytes))
        knn_prediction = knn_model.predict(image)[0]
        svc_prediction = svc_model.predict(image)[0]
        return jsonify(
            preview=image.reshape(8, 8).tolist(),
            knn={
                "prediction": int(knn_prediction),
                "confidence": float(
                    probability_for_prediction(
                        knn_model, image, knn_prediction
                    )
                ),
            },
            svc={
                "prediction": int(svc_prediction),
                "confidence": float(
                    probability_for_prediction(svc_model, image, svc_prediction)
                ),
            },
        )
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        return jsonify(error=f"Nem sikerült feldolgozni a képet: {error}"), 400


@app.errorhandler(413)
def request_too_large(_error):
    return jsonify(error="A kép túl nagy. Próbálj kisebb képet."), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)