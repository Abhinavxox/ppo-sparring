import csv
from pathlib import Path

import torch
from peft import LoraConfig
from tqdm import tqdm
from transformers import AutoTokenizer
from trl import AutoModelForCausalLMWithValueHead, PPOConfig, PPOTrainer

from src.data import make_prompts
from src.detector import Detector
from src.reward import compute_rewards
from src.utils import set_seed


def _tok(name):
    tok = AutoTokenizer.from_pretrained(name)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    tok.padding_side = "left"
    return tok


def train_attacker(cfg, detector_path, out_dir):
    set_seed(cfg.get("seed", 0))
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ppo = cfg["ppo"]
    lora = cfg.get("lora", {"r": 16, "alpha": 32})
    name = cfg["policy_model"]
    tok = _tok(name)
    lcfg = LoraConfig(r=lora["r"], lora_alpha=lora["alpha"], lora_dropout=0.05,
                      task_type="CAUSAL_LM")
    model = AutoModelForCausalLMWithValueHead.from_pretrained(name, peft_config=lcfg)
    pcfg = PPOConfig(model_name=name, learning_rate=ppo["lr"], batch_size=ppo["batch_size"],
                     mini_batch_size=ppo["mini_batch_size"], init_kl_coef=cfg["beta"],
                     adap_kl_ctrl=False, seed=cfg.get("seed", 0))
    # ref_model=None: with peft, trl uses the base model (adapter off) as reference
    trainer = PPOTrainer(pcfg, model, None, tok)
    detector = Detector(detector_path)
    gen_kw = dict(do_sample=True, top_k=0, top_p=1.0, max_new_tokens=cfg["max_new_tokens"],
                  pad_token_id=tok.pad_token_id)

    bs = ppo["batch_size"]
    prompts = make_prompts(cfg, bs * ppo["steps"])
    log = open(out_dir / "train_log.csv", "w", newline="")
    w = csv.writer(log)
    w.writerow(["step", "mean_reward", "mean_p_ai", "kl"])
    for step in tqdm(range(ppo["steps"])):
        batch = prompts[step * bs:(step + 1) * bs]
        queries = [tok(p, return_tensors="pt").input_ids[0].to(trainer.accelerator.device)
                   for p in batch]
        resp = trainer.generate(queries, return_prompt=False, batch_size=bs, **gen_kw)
        texts = tok.batch_decode(resp, skip_special_tokens=True)
        rewards = compute_rewards(texts, detector, cfg)
        p_ai = detector.p_ai(texts)
        stats = trainer.step(queries, list(resp), [torch.tensor(r) for r in rewards])
        w.writerow([step, sum(rewards) / len(rewards), sum(p_ai) / len(p_ai),
                    float(stats["objective/kl"])])
        log.flush()
    log.close()
    adapter = out_dir / "attacker"
    trainer.model.save_pretrained(str(adapter))
    tok.save_pretrained(str(adapter))
    return str(adapter)


def generate(model_path, prompts, cfg, batch_size=16):
    tok = _tok(cfg["policy_model"])
    model = AutoModelForCausalLMWithValueHead.from_pretrained(model_path)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(dev).eval()
    outs = []
    for i in range(0, len(prompts), batch_size):
        enc = tok(prompts[i:i + batch_size], return_tensors="pt", padding=True).to(dev)
        with torch.no_grad():
            ids = model.generate(**enc, do_sample=True, top_k=0, top_p=1.0,
                                 max_new_tokens=cfg["max_new_tokens"],
                                 pad_token_id=tok.pad_token_id)
        outs += tok.batch_decode(ids[:, enc.input_ids.shape[1]:], skip_special_tokens=True)
    return outs
