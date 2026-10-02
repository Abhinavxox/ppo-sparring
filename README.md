# ppo-sparring

ppo-trained attackers as a tool for building stronger ai-text detectors. an attacker is trained with ppo to evade a detector, then its outputs are used to retrain the detector. see PLAN.md for the full plan and src/INTERFACES.md for module contracts.

## setup
```
pip install -r requirements.txt
echo "HF_TOKEN=your_token" > .env
```

## run order
run everything from the repo root.
```
python -m scripts.train_detector --config configs/smoke.yaml   # quick check first
python -m scripts.train_detector --config configs/base.yaml
python -m scripts.train_attacker --config configs/base.yaml
python -m scripts.run_rq3 --config configs/base.yaml --attacker <attacker_path>
```
run_rq3 writes results/rq3.csv. omit --attacker to skip the ppo source. the smoke, train_detector and train_attacker entry points are owned by other modules; use the matching functions in src/ if a script is missing.

## ethics
this is defensive research: the attacker exists to harden detectors. attacker weights are not released, only code and aggregate results.
