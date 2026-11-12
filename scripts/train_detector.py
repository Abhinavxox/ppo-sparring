import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.data import load_splits
from src.detector import Detector, train_detector
from src.evaluate import detection_metrics
from src.utils import load_config, make_run_dir, save_json, set_seed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    args = ap.parse_args()

    cfg = load_config(args.config)
    set_seed(cfg["seed"])
    out_dir = make_run_dir("train_detector")
    splits = load_splits(cfg)
    path = train_detector(splits["train"], splits["val"], cfg, out_dir)

    det = Detector(path)
    scores = det.p_ai([x["text"] for x in splits["test"]])
    metrics = detection_metrics([x["label"] for x in splits["test"]], scores)
    metrics["detector_path"] = path
    save_json(metrics, out_dir / "metrics.json")
    print(metrics)


if __name__ == "__main__":
    main()
