import math
import numpy as np


def rep3(text):
    """fraction of repeated word 3-grams"""
    w = text.split()
    if len(w) < 3:
        return 0.0
    grams = [tuple(w[i:i + 3]) for i in range(len(w) - 2)]
    return 1.0 - len(set(grams)) / len(grams)


def compute_rewards(texts, detector, cfg, ppl_fn=None):
    p_ai = detector.p_ai(texts)
    if cfg.get("reward_type") == "exp":
        return [float(np.clip(20 * math.exp(-5 * p), -10, 10)) for p in p_ai]
    lam = cfg.get("lambda_q", 0.5)
    ppl_max = cfg.get("ppl_max", 100)
    ppls = ppl_fn(texts) if ppl_fn is not None else None
    out = []
    for i, (t, p) in enumerate(zip(texts, p_ai)):
        q = -rep3(t)
        if ppls is not None:
            q -= max(0.0, ppls[i] - ppl_max) / ppl_max
        out.append(float((1 - p) + lam * q))
    return out
