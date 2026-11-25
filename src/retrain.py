"""retrain the detector with hard ai texts added."""
from src.detector import train_detector


def retrain_detector(base_train, hard_texts, val, cfg, out_dir) -> str:
    extra = [{"text": t, "label": 1} for t in hard_texts]
    return train_detector(list(base_train) + extra, val, cfg, out_dir)
