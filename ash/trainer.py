
import pandas as pd
import joblib

from pathlib import Path
from ash.brain import ASHBrain


ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = ROOT / "data" / "training_data.csv"
MODEL_DIR = ROOT / "models"
MODEL_FILE = MODEL_DIR / "ash_brain.joblib"


def train_ash():

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "ASH training dataset was not found."
        )

    data = pd.read_csv(DATA_FILE)

    if not {"text", "intent"}.issubset(data.columns):
        raise ValueError(
            "Dataset must contain text and intent columns."
        )

    data = data.dropna(subset=["text", "intent"])

    if data["intent"].nunique() < 2:
        raise ValueError(
            "ASH needs at least two intent categories."
        )

    brain = ASHBrain()

    brain.train(
        data["text"].astype(str).tolist(),
        data["intent"].astype(str).tolist()
    )

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(brain.model, MODEL_FILE)

    return {
        "status": "trained",
        "samples": len(data),
        "categories": data["intent"].nunique()
    }


if __name__ == "__main__":
    print(train_ash())
