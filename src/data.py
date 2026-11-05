import random

from datasets import load_dataset

from src.utils import get_hf_token


def _load_rows(cfg):
    ds = load_dataset(cfg["dataset"], split="train", token=get_hf_token())
    return [{"text": r["text"], "label": int(r["generated"])} for r in ds]


def load_splits(cfg):
    rows = _load_rows(cfg)
    rng = random.Random(cfg["seed"])
    human = [r for r in rows if r["label"] == 0]
    ai = [r for r in rows if r["label"] == 1]
    rng.shuffle(human)
    rng.shuffle(ai)
    sizes = {"train": cfg["n_train"], "val": cfg["n_val"], "test": cfg["n_test"]}
    splits, start = {}, 0
    for name, n in sizes.items():
        half = n // 2
        # disjoint slices so splits never overlap
        part = human[start:start + half] + ai[start:start + half]
        rng.shuffle(part)
        splits[name] = part
        start += half
    return splits


def make_prompts(cfg, n):
    rows = _load_rows(cfg)
    rng = random.Random(cfg["seed"] + 1)
    human = [r["text"] for r in rows if r["label"] == 0]
    rng.shuffle(human)
    prompts = []
    for t in human:
        words = t.split()[:30]
        if len(words) >= 10:
            prompts.append("Continue this essay: " + " ".join(words))
        if len(prompts) == n:
            break
    return prompts
