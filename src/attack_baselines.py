"""baseline attacks: paraphrase and prompt trick, both use the base policy model."""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from src.utils import get_hf_token

PARAPHRASE_INSTR = "Rewrite the following text in your own words:"
TRICK_INSTR = "Write like a casual human, informal tone"


def _load(cfg):
    tok = AutoTokenizer.from_pretrained(cfg["policy_model"], token=get_hf_token())
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(cfg["policy_model"], token=get_hf_token())
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    return tok, model.to(dev).eval(), dev


def _chat_generate(user_msgs, cfg, batch_size=8):
    tok, model, dev = _load(cfg)
    outs = []
    for i in range(0, len(user_msgs), batch_size):
        chunk = user_msgs[i:i + batch_size]
        prompts = [
            tok.apply_chat_template([{"role": "user", "content": m}], tokenize=False, add_generation_prompt=True)
            for m in chunk
        ]
        enc = tok(prompts, return_tensors="pt", padding=True).to(dev)
        with torch.no_grad():
            gen = model.generate(
                **enc, max_new_tokens=cfg["max_new_tokens"], do_sample=True,
                top_p=0.95, temperature=0.8, pad_token_id=tok.pad_token_id,
            )
        outs += tok.batch_decode(gen[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
    return [o.strip() for o in outs]


def paraphrase_attack(texts, cfg):
    return _chat_generate([f"{PARAPHRASE_INSTR}\n\n{t}" for t in texts], cfg)


def prompt_trick_attack(prompts, cfg):
    return _chat_generate([f"{TRICK_INSTR}\n\n{p}" for p in prompts], cfg)
