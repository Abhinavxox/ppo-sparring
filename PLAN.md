# ppo-sparring: research plan

> **One-line idea:** Train a small language model with PPO to fool an AI-text detector. Then use the text it produces to retrain the detector, and measure whether the detector gets stronger than it would from cheaper attacks.

The plan is written the way a researcher would approach it: start simple, get one thing working end to end, measure it honestly, then add one piece at a time.

---

## 0. How to approach the research

1. **State the question before writing code.** Every experiment answers one question, and every result goes in a table.
2. **Build the smallest version first.** Use a tiny model, a few hundred samples and a run that finishes in minutes. Scale up only once it works.
3. **Always keep a baseline.** "Better" means better than something you measured yourself.
4. **Change one thing at a time.** If you change the model and the reward together, you won't know which one mattered.
5. **Write down what you did and what you saw, every working day.** That log becomes your methods section.
6. **Report negative results too.** "PPO wasn't better than paraphrasing" is a valid finding.

---

## 1. The problem, stated simply

There are two players:

- **Detector `D`** reads a text `x` and outputs `p_AI(x)`, the probability that the text is AI-written (between 0 and 1).
- **Generator (attacker) `π`** is a language model that receives a prompt `s` and writes a text `x`.

The game:
- The attacker wants `p_AI(x)` to be **low**, while the text stays **good**: fluent, on topic and not gibberish.
- The detector wants `p_AI(x)` to be **high** for AI text and **low** for human text.

**What we study:**
1. How easily a cheap detector is beaten by an attacker trained against it.
2. Whether the beaten detector, retrained on the attacker's text, becomes more robust, including against attacks it never saw.
3. How this compares with simpler ways of producing "hard" examples, such as paraphrasing and prompt tricks.

---

## 2. Research questions

| # | Question | What a result looks like |
|---|---|---|
| RQ1 | Can PPO drive a detector's AI score down? Does that transfer to other detectors? | Detection rate before and after, on D0 and on 2–3 unseen detectors |
| RQ2 | What does it cost in text quality? | Perplexity, repetition, similarity to the prompt topic, a small human check |
| RQ3 (main) | Is PPO-generated text better training data for a detector than paraphrased or prompt-tricked text? | Retrained detector scores on held-out attacks |
| RQ4 (stretch) | If you repeat attack → retrain → attack, does it converge? | Curves over 2–3 rounds |

---

## 3. The formulation, step by step

### 3.1 The detector (D0)

- A small classifier: DistilBERT or RoBERTa-base with a 2-class head.
- Trained on human vs. AI text from a public dataset.
- Output: `p_AI(x) = softmax(logits)[AI]`.
- Loss: ordinary cross-entropy.

```
L_det = − [ y · log p_AI(x) + (1 − y) · log(1 − p_AI(x)) ]      y = 1 if AI, 0 if human
```

### 3.2 The attacker as an RL problem

Think of writing text as taking actions:

| RL term | In this project |
|---|---|
| State `s` | The prompt plus the tokens written so far |
| Action `a` | The next token |
| Policy `π_θ(a | s)` | The language model's next-token probabilities |
| Episode | Writing one full response |
| Reward `R` | Given once at the end, after the detector scores the whole text |

### 3.3 The reward

Keep it simple, and build it in three pieces:

```
R(x) = R_evade(x) + λ_q · R_quality(x)
```

**Evasion part.** Reward the attacker for a low AI score:

```
R_evade(x) = 1 − p_AI(x)            (between 0 and 1)
```

The old project used `20·exp(−5·p_AI)`. Keep that as an ablation later, but start with the linear version because it is easier to reason about.

**Quality part.** Stop the model from "cheating" with garbage text:

```
R_quality(x) = − rep(x) − max(0, PPL(x) − PPL_max) / PPL_max
```

- `rep(x)` is the fraction of repeated 3-grams. It catches loops like "the the the".
- `PPL(x)` is perplexity under a separate frozen reference model. It catches gibberish.
- `λ_q` sets how much quality matters. Start at 0.5.

### 3.4 Don't drift too far: the KL penalty

The model being trained is `π_θ`. A frozen copy of the starting model is `π_ref`. At every token, penalize moving away from it:

```
KL_t = log π_θ(a_t | s_t) − log π_ref(a_t | s_t)

per-token reward r_t = − β · KL_t          (for every token)
                     + R(x)                (added at the last token only)
```

`β` is around 0.05–0.2. This is the main thing that keeps the text readable.

### 3.5 PPO update (what the library does for you)

1. **Collect.** Sample prompts, let `π_θ` write responses, score them, and store the log-probs and value estimates.
2. **Advantage.** Measure how much better each action was than expected (GAE):
   ```
   δ_t = r_t + γ · V(s_{t+1}) − V(s_t)
   A_t = δ_t + γλ · δ_{t+1} + (γλ)² · δ_{t+2} + …
   ```
   Then whiten the advantages (subtract the mean, divide by the standard deviation).
3. **Ratio.** Compare the new policy to the policy that collected the data:
   ```
   ρ_t = π_θ(a_t | s_t) / π_old(a_t | s_t)
   ```
4. **Clipped objective.** Maximize, with ε ≈ 0.2:
   ```
   L_PPO = E[ min( ρ_t · A_t ,  clip(ρ_t, 1−ε, 1+ε) · A_t ) ]
   ```
5. **Value loss.** Train `V` to predict returns: `L_V = (V(s_t) − return_t)²`.
6. Repeat.

You will use TRL rather than writing PPO from scratch. You should still be able to explain every line above, because your viva will ask.

**What went wrong in the old notebook:** the reward came from the dataset label, not from text the model generated, and the model never generated anything during training. Fixing that one thing is what makes it real RL.

### 3.6 Retraining the detector (the main contribution)

Use four sources of "hard" AI text, each with the **same number of samples N**:

| Source | How it's produced |
|---|---|
| A. None | Original training data only (baseline) |
| B. Paraphrase | Run base-model outputs through a paraphraser (e.g. a T5 paraphraser or the base LLM asked to "rewrite this") |
| C. Prompt trick | Ask the base model to "write like a human, informal, with typos" |
| D. PPO attacker | Samples from the trained attacker |

For each source, retrain D0 on `original data + N samples`, then test **everything** on the same held-out set. That set includes attacks the detector never trained on.

```
D_new(source) = train(D0, original ∪ hard_samples(source))
```

### 3.7 Metrics

| What | Metric | Why |
|---|---|---|
| Detection | **AUROC** | Doesn't depend on a threshold |
| Detection | **TPR @ 1% FPR** | What matters in practice: how much AI text you catch while rarely accusing humans |
| Evasion | Mean `p_AI`, evasion rate (`p_AI < 0.5`) | Is the attack working? |
| Quality | Perplexity under a frozen model, distinct-n, repetition | Is the text still good? |
| Meaning | Embedding cosine similarity between the response and a reference answer | Did it stay on topic? |
| Human check | 50 samples rated 1–5 for fluency, ideally by 2 people | Sanity check |

**Statistics:** run every main result with **3 seeds**. Report the mean ± standard deviation. For detector comparisons, use bootstrap 95% confidence intervals on AUROC.

---

## 4. Data

| Use | Source | Size to start |
|---|---|---|
| Train D0 | `andythetechnerd03/AI-human-text` (from the old work) | 5k balanced |
| Prompts for the attacker | Essay or question prompts taken from the same dataset's human texts (first sentence as the prompt) | 1–2k |
| Held-out test | A different dataset or domain, e.g. a RAID slice or another HF human/AI set | 2k |
| Unseen detectors | Binoculars or Fast-DetectGPT (zero-shot) plus an off-the-shelf RoBERTa detector | — |

**Rule:** the test set is never used for training or for tuning hyperparameters. Make a separate validation split for tuning.

---

## 5. Models and compute

| Role | Choice | Notes |
|---|---|---|
| Attacker policy | Qwen2.5-0.5B-Instruct, then 1.5B | LoRA only; fits on a single 16–24 GB GPU or a Colab T4/A100 |
| Reference model | Frozen copy of the attacker | Used for the KL penalty |
| Perplexity judge | A different small model (e.g. GPT-2 medium) | So the attacker can't game its own judge |
| Detector D0 | DistilBERT-base | Fast to retrain several times |

---

## 6. Code structure

```
ppo-sparring/
├── configs/                 # one yaml per experiment: model, β, λ_q, lr, seeds
├── src/
│   ├── data.py              # load, clean, split, make prompts
│   ├── detector.py          # train / load / score D0  → p_AI(x)
│   ├── reward.py            # R_evade, R_quality, combine
│   ├── attack_ppo.py        # TRL PPO loop with LoRA
│   ├── attack_baselines.py  # paraphrase + prompt-trick generators
│   ├── retrain.py           # detector retraining per source
│   ├── evaluate.py          # AUROC, TPR@1%FPR, quality metrics
│   └── utils.py             # seeding, logging, saving
├── experiments/             # shell scripts that run each RQ end to end
├── results/                 # csv tables + plots (small files only)
├── notes/                   # reading notes, daily log (written by you)
└── docs/prior/              # earlier paper + proposal
```

**Engineering rules**
- Set seeds everywhere.
- Each run saves its config, git commit hash and metrics to `results/<run_id>/`.
- Keep secrets (HF token) in a `.env` file listed in `.gitignore`. Never put them in a notebook.
- Don't commit model weights. Commit only the code to reproduce them.
- Use Weights & Biases or plain CSV logging for reward curves.

---

## 7. Phases and timeline (about 12 weeks)

### Phase 1: Foundations (weeks 1–2)
- Read the core papers (see `notes/related-work.md`). Write half a page per paper in your own words.
- Write a one-paragraph problem statement and get your supervisor's sign-off.
- Set up the repo, environment, `.gitignore` and `requirements.txt`.
- **Exit check:** you can explain PPO, KL penalty and AUROC on a whiteboard.

### Phase 2: Detector D0 (week 3)
- `data.py` and `detector.py`. Train DistilBERT and report AUROC on validation and test.
- Score the unseen detectors on the same test set.
- **Exit check:** Table 1, the baseline detectors.

### Phase 3: Minimal PPO loop (weeks 4–5)
- `reward.py` with evasion only, then `attack_ppo.py` on 0.5B with 200 prompts.
- Plot reward, KL and mean `p_AI` over training steps.
- Read 20 samples by hand.
- Then add `R_quality` and compare.
- **Exit check:** the reward rises, the KL stays bounded and the text is still readable.

### Phase 4: RQ1 and RQ2, measuring the attack (week 6)
- Full run, 3 seeds. Evaluate on D0 and the unseen detectors, plus quality metrics.
- Ablations: β ∈ {0.05, 0.1, 0.2}, λ_q ∈ {0, 0.5, 1}, and linear vs. exponential reward.
- **Exit check:** Tables 2–3 and reward-curve plots.

### Phase 5: Baseline attacks (week 7)
- `attack_baselines.py`: produce paraphrase and prompt-trick samples, with N equal to the PPO sample count.
- Measure how well each evades D0, for comparison with PPO.

### Phase 6: RQ3, retraining the detector (weeks 8–9)
- `retrain.py`: four sources × 3 seeds.
- Evaluate on the held-out set, split by attack type.
- **Exit check:** Table 4, the main result.

### Phase 7: RQ4, iterating (week 10, optional)
- Round 2: retrain the attacker against `D_new(PPO)`, then retrain the detector again. Plot AUROC per round.
- If time is short, cut this phase.

### Phase 8: Writing (weeks 11–12)
- Order: method → results → related work → introduction → abstract (written last).
- Add error analysis: show 5 examples where the detector failed and explain why.
- Add limitations and ethics: small models, one domain, attacker weights not released.
- Send to your supervisor and revise.

---

## 8. Planned tables and figures

1. Baseline detectors on the test set (AUROC, TPR@1%FPR)
2. Attack strength: `p_AI` before and after, on each detector
3. Quality cost per attack type
4. **Main:** retrained detector by augmentation source, on held-out attacks
5. Figure: training curves (reward, KL, `p_AI`)
6. Figure: AUROC vs. round (if RQ4 is done)
7. Qualitative examples

---

## 9. Risks and fallbacks

| Risk | Sign | Fix |
|---|---|---|
| Reward hacking | `p_AI` drops but the text is gibberish or repetitive | Raise λ_q or β, add a length penalty, read samples |
| PPO unstable or OOM | Reward collapses or NaNs; out of memory | Smaller batch, LoRA rank 8, 0.5B model, lower learning rate; try RLOO/GRPO in TRL |
| Attack doesn't transfer | Unseen detectors still catch the text | That's a finding; report it |
| PPO no better than paraphrase in RQ3 | Main table is flat | Also a finding: "cheap augmentation is enough". Analyse why |
| Not enough GPU time | — | Fewer seeds for ablations; keep 3 seeds only for the main tables |

---

## 10. Weekly routine

- **Monday:** pick the one question for the week.
- **Each day:** run, look at the outputs, write 5 lines in your log.
- **Friday:** update the results table and send your supervisor a short status note.
- Commit small and often, with clear messages.

---

## 11. Ethics and credit

- Attacker weights are not released. Detector code and evaluation are released.
- Cite the earlier paper and its co-authors (K. Tejo Vardhan, N. K. Singh).
- Declare any AI-tool use according to your university's policy.
