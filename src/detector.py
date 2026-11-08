import os
import torch
from datasets import Dataset
from transformers import (AutoModelForSequenceClassification, AutoTokenizer,
                          Trainer, TrainingArguments)

MAX_LEN = int(os.environ.get("DET_MAX_LEN", 512))


def get_device():
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def _to_dataset(items, tok):
    ds = Dataset.from_dict({"text": [i["text"] for i in items],
                            "label": [i["label"] for i in items]})
    return ds.map(lambda b: tok(b["text"], truncation=True, max_length=MAX_LEN),
                  batched=True, remove_columns=["text"])


def train_detector(train, val, cfg, out_dir):
    name = cfg["detector_model"]
    tok = AutoTokenizer.from_pretrained(name)
    model = AutoModelForSequenceClassification.from_pretrained(name, num_labels=2)
    args = TrainingArguments(
        output_dir=str(out_dir) + "/ckpt",
        num_train_epochs=cfg.get("det_epochs", 2),
        per_device_train_batch_size=cfg.get("det_batch_size", 16),
        per_device_eval_batch_size=32,
        learning_rate=cfg.get("det_lr", 2e-5),
        eval_strategy="epoch",
        save_strategy="no",
        seed=cfg["seed"],
        report_to="none",
    )
    trainer = Trainer(model=model, args=args,
                      train_dataset=_to_dataset(train, tok),
                      eval_dataset=_to_dataset(val, tok),
                      data_collator=None, processing_class=tok)
    trainer.train()
    path = str(out_dir) + "/detector"
    trainer.save_model(path)
    tok.save_pretrained(path)
    return path


class Detector:
    def __init__(self, path_or_name, device=None):
        self.device = device or get_device()
        self.tok = AutoTokenizer.from_pretrained(path_or_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(
            path_or_name, num_labels=2).to(self.device).eval()

    @torch.no_grad()
    def p_ai(self, texts, batch_size=16):
        out = []
        for i in range(0, len(texts), batch_size):
            enc = self.tok(texts[i:i + batch_size], truncation=True,
                           max_length=MAX_LEN, padding=True,
                           return_tensors="pt").to(self.device)
            probs = torch.softmax(self.model(**enc).logits, dim=-1)[:, 1]
            out.extend(probs.cpu().tolist())
        return out
