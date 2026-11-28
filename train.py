import csv
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_digits
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC


PROJECT_ROOT = Path(__file__).resolve().parent
RESULTS_DIR = PROJECT_ROOT / "results"


def evaluate_model(model, X_train, y_train, X_test, y_test):
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = {
        "accuracy": accuracy_score(y_test, predictions),
        "macro_f1": f1_score(y_test, predictions, average="macro"),
    }
    return metrics, predictions


def save_confusion_matrix(y_test, predictions):
    matrix = confusion_matrix(y_test, predictions, labels=np.arange(10))
    figure, axis = plt.subplots(figsize=(8, 8))
    image = axis.imshow(matrix, interpolation="nearest", cmap="Blues")
    figure.colorbar(image, ax=axis)
    axis.set(
        xticks=np.arange(10),
        yticks=np.arange(10),
        xlabel="Becsült címke",
        ylabel="Valódi címke",
        title="kNN tévesztési mátrix",
    )
    axis.set_xticklabels(np.arange(10))
    axis.set_yticklabels(np.arange(10))

    threshold = matrix.max() / 2
    for row in range(matrix.shape[0]):
        for column in range(matrix.shape[1]):
            axis.text(
                column,
                row,
                str(matrix[row, column]),
                ha="center",
                va="center",
                color="white" if matrix[row, column] > threshold else "black",
            )

    figure.tight_layout()
    figure.savefig(RESULTS_DIR / "knn_confusion_matrix.png", dpi=150)
    plt.close(figure)


def save_demo_sample(image, true_label):
    figure, axis = plt.subplots(figsize=(3, 3))
    axis.imshow(image, cmap="gray_r", interpolation="nearest")
    axis.set_title(f"Valódi címke: {true_label}")
    axis.axis("off")
    figure.tight_layout()
    output_path = RESULTS_DIR / f"demo_sample_true_label_{true_label}.png"
    figure.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(figure)


def main():
    RESULTS_DIR.mkdir(exist_ok=True)
    digits = load_digits()
    X_train, X_test, y_train, y_test, _, images_test = train_test_split(
        digits.data,
        digits.target,
        digits.images,
        test_size=0.2,
        stratify=digits.target,
        random_state=42,
    )

    models = {
        "kNN": KNeighborsClassifier(n_neighbors=3),
        "SVC": SVC(probability=True, random_state=42),
    }
    results = []
    predictions_by_model = {}

    for model_name, model in models.items():
        metrics, predictions = evaluate_model(
            model, X_train, y_train, X_test, y_test
        )
        results.append({"model": model_name, **metrics})
        predictions_by_model[model_name] = predictions
        print(f"{model_name} tesztpontosság: {metrics['accuracy']:.4f}")
        print(f"{model_name} macro F1: {metrics['macro_f1']:.4f}")

    with (RESULTS_DIR / "metrics.csv").open(
        "w", newline="", encoding="utf-8"
    ) as results_file:
        writer = csv.DictWriter(
            results_file, fieldnames=["model", "accuracy", "macro_f1"]
        )
        writer.writeheader()
        writer.writerows(results)

    joblib.dump(models["kNN"], PROJECT_ROOT / "knn_model.joblib")
    joblib.dump(models["SVC"], PROJECT_ROOT / "svc_model.joblib")
    save_confusion_matrix(y_test, predictions_by_model["kNN"])
    save_demo_sample(images_test[0], int(y_test[0]))


if __name__ == "__main__":
    main()