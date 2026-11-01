# Module interfaces (the shared contract)

All modules live in `src/` and import each other as `from src.x import y`. Run everything from the repo root.

## src/utils.py (done)
- `set_seed(seed: int)`
- `load_config(path) -> dict`
- `make_run_dir(name) -> Path`: creates `results/<name>_<timestamp>/` and saves the git hash there
- `save_json(obj, path)`
- `get_hf_token() -> str | None`: read from the environment or `.env`; never hard-code it

## src/data.py
- `load_splits(cfg) -> dict[str, list[dict]]` with keys `train`, `val`, `test`. Each item is `{"text": str, "label": int}`, where 1 means AI and 0 means human.
- `make_prompts(cfg, n) -> list[str]`: prompts for the attacker, built from the opening of human texts

## src/detector.py
- `train_detector(train, val, cfg, out_dir) -> str`: returns the path of the saved model
- `class Detector(path_or_name, device=None)`, with method `.p_ai(texts: list[str], batch_size=16) -> list[float]`

## src/evaluate.py
- `detection_metrics(labels, scores) -> dict`: auroc, tpr_at_1fpr
- `quality_metrics(texts, ppl_model="gpt2-medium") -> dict`: ppl, rep3, distinct2
- `evasion_metrics(scores) -> dict`: mean_p_ai, evasion_rate (fraction with p < 0.5)

## src/reward.py
- `compute_rewards(texts, detector: Detector, cfg, ppl_fn=None) -> list[float]`, where R = (1 − p_ai) + λ_q · R_quality
- `rep3(text) -> float`

## src/attack_ppo.py
- `train_attacker(cfg, detector_path, out_dir)`: TRL PPO with a LoRA policy
- `generate(model_path, prompts, cfg) -> list[str]`

## src/attack_baselines.py
- `paraphrase_attack(texts, cfg) -> list[str]`
- `prompt_trick_attack(prompts, cfg) -> list[str]`

## src/retrain.py
- `retrain_detector(base_train, hard_texts, val, cfg, out_dir) -> str`: hard_texts are labelled 1 (AI)

## Config keys (configs/*.yaml)
seed, dataset, n_train, n_val, n_test, detector_model, policy_model, ppl_model, max_new_tokens, lambda_q, beta (KL), ppo: {lr, batch_size, mini_batch_size, steps}, lora: {r, alpha}, n_hard
