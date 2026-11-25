import numpy as np
import torch
from sklearn.metrics import roc_auc_score, roc_curve


def detection_metrics(labels, scores):
    auroc = roc_auc_score(labels, scores)
    fpr, tpr, _ = roc_curve(labels, scores)
    ok = fpr <= 0.01
    return {"auroc": float(auroc), "tpr_at_1fpr": float(tpr[ok].max())}


def evasion_metrics(scores):
    s = np.asarray(scores, dtype=float)
    return {"mean_p_ai": float(s.mean()), "evasion_rate": float((s < 0.5).mean())}


def rep3(text):
    w = text.split()
    grams = [tuple(w[i:i + 3]) for i in range(len(w) - 2)]
    if not grams:
        return 0.0
    return 1 - len(set(grams)) / len(grams)


def distinct2(text):
    w = text.split()
    grams = [tuple(w[i:i + 2]) for i in range(len(w) - 1)]
    if not grams:
        return 0.0
    return len(set(grams)) / len(grams)


@torch.no_grad()
def perplexity(texts, model_name="gpt2-medium", batch_size=8, device=None):
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from src.detector import get_device
    device = device or get_device()
    tok = AutoTokenizer.from_pretrained(model_name)
    tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(model_name).to(device).eval()
    ppls = []
    for i in range(0, len(texts), batch_size):
        enc = tok(texts[i:i + batch_size], return_tensors="pt", padding=True,
                  truncation=True, max_length=512).to(device)
        logits = model(**enc).logits[:, :-1]
        targets = enc["input_ids"][:, 1:]
        mask = enc["attention_mask"][:, 1:].float()
        nll = torch.nn.functional.cross_entropy(
            logits.transpose(1, 2), targets, reduction="none")
        per_text = (nll * mask).sum(1) / mask.sum(1).clamp(min=1)
        ppls.extend(torch.exp(per_text).cpu().tolist())
    return ppls


def quality_metrics(texts, ppl_model="gpt2-medium"):
    return {
        "ppl": float(np.mean(perplexity(texts, ppl_model))),
        "rep3": float(np.mean([rep3(t) for t in texts])),
        "distinct2": float(np.mean([distinct2(t) for t in texts])),
    }
