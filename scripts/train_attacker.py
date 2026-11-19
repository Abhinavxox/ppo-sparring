import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.attack_ppo import train_attacker
from src.utils import load_config, make_run_dir

ap = argparse.ArgumentParser()
ap.add_argument("--config", required=True)
ap.add_argument("--detector", required=True)
a = ap.parse_args()
cfg = load_config(a.config)
out = make_run_dir("attacker")
print(train_attacker(cfg, a.detector, out))
