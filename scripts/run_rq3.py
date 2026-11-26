"""rq3: retrain detector per hard-text source, evaluate on test and held-out attacks."""
import argparse
import csv
from pathlib import Path

from src.attack_baselines import paraphrase_attack, prompt_trick_attack
from src.attack_ppo import generate
from src.data import load_splits, make_prompts
from src.detector import Detector
from src.evaluate import detection_metrics
from src.retrain import retrain_detector
from src.utils import load_config, set_seed

ALL_SOURCES = ["none", "paraphrase", "prompt_trick", "ppo"]


def make_texts(source, prompts, ai_texts, cfg, attacker):
    if source == "paraphrase":
        return paraphrase_attack(ai_texts, cfg)
    if source == "prompt_trick":
        return prompt_trick_attack(prompts, cfg)
    if source == "ppo":
        return generate(attacker, prompts, cfg)
    return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/base.yaml")
    ap.add_argument("--attacker", default=None)
    ap.add_argument("--out", default="results/rq3.csv")
    a = ap.parse_args()
    cfg = load_config(a.config)
    sources = [s for s in ALL_SOURCES if s != "ppo" or a.attacker]

    d = load_splits(cfg)
    n_hard = cfg["n_hard"]
    n_eval = max(1, min(cfg["n_test"] // 10, n_hard))
    prompts = make_prompts(cfg, n_hard + n_eval)
    hard_prompts, eval_prompts = prompts[:n_hard], prompts[n_hard:n_hard + n_eval]
    ai_train = [x["text"] for x in d["train"] if x["label"] == 1]
    ai_hard = ai_train[:n_hard]
    ai_eval = [x["text"] for x in d["test"] if x["label"] == 1][:n_eval]

    # held-out attack texts, made once from prompts not used for training
    set_seed(cfg["seed"])
    heldout = {s: make_texts(s, eval_prompts, ai_eval, cfg, a.attacker) for s in sources if s != "none"}
    test_labels = [x["label"] for x in d["test"]]
    test_texts = [x["text"] for x in d["test"]]
    human_test = [x["text"] for x in d["test"] if x["label"] == 0]

    rows = []
    for seed in cfg["seeds"]:
        set_seed(seed)
        for src in sources:
            hard = make_texts(src, hard_prompts, ai_hard, cfg, a.attacker)
            out_dir = Path("results") / "rq3_runs" / f"{src}_s{seed}"
            path = retrain_detector(d["train"], hard, d["val"], cfg, str(out_dir))
            det = Detector(path)
            m = detection_metrics(test_labels, det.p_ai(test_texts))
            rows.append({"source": src, "seed": seed, "eval_set": "test", **m})
            h_scores = det.p_ai(human_test)
            for atk, texts in heldout.items():
                labels = [0] * len(human_test) + [1] * len(texts)
                m = detection_metrics(labels, h_scores + det.p_ai(texts))
                rows.append({"source": src, "seed": seed, "eval_set": f"heldout_{atk}", **m})
            print(f"done {src} seed {seed}", flush=True)

    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    keys = list(rows[0].keys())
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
