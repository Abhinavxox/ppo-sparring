import json
import os
import random
import subprocess
from datetime import datetime
from pathlib import Path

import numpy as np
import yaml


def set_seed(seed: int):
    random.seed(seed)
    np.random.seed(seed)
    try:
        import torch
        torch.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass


def load_config(path) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


def save_json(obj, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)


def make_run_dir(name) -> Path:
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    d = Path("results") / f"{name}_{stamp}"
    d.mkdir(parents=True, exist_ok=True)
    try:
        h = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except Exception:
        h = "nogit"
    (d / "git_hash.txt").write_text(h)
    return d


def get_hf_token():
    tok = os.environ.get("HF_TOKEN")
    if tok:
        return tok
    env = Path(".env")
    if env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("HF_TOKEN="):
                return line.split("=", 1)[1].strip()
    return None
