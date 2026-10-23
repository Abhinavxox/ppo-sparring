# Which Hard Negatives Harden AI-Text Detectors? An Equal-Budget Comparison of Paraphrase, Prompt, Perturbation and RL-Trained Attackers

*Research proposal, draft 1. Citations marked [V] are verified against arXiv or the ACL Anthology. [V-id] means the ID and authors are confirmed but the venue still needs checking. Full notes are in `notes/lit/`.*

---

## 0. The paper in one paragraph

**Problem:** AI-text detectors are easily evaded. The standard fix is to retrain them on "hard" AI-written examples, but every study so far uses one kind of hard example, so nobody knows which kind actually works.

**What this paper does:** it takes one detector and hardens it four ways (paraphrases, human-style prompts, token edits and a PPO-trained attacker), using the same number of examples each time. It then measures which way best catches unseen attacks, at what cost in false alarms on human text, and whether the gain survives a new attack.

**Why it matters:** it tells practitioners whether expensive RL attackers are worth training, or whether cheap paraphrasing is enough.

---

## 1. Problem

Detectors for machine-generated text are deployed in education, publishing and content moderation, yet they are easy to evade.
- Paraphrasing alone cut DetectGPT's detection rate at 1% FPR from 70.3% to 4.6% (Krishna et al., 2023).
- Fine-tuning a generator against a detector, with DPO, transfers to other detectors (Nicks et al., 2024).
- Since 2025, GRPO-trained evaders (AuthorMist, StealthRL, SHADE) report even lower detection rates.

The defensive response has been **adversarial training**: show the detector hard examples so it learns to catch them.
- RADAR co-trains a detector with a PPO-trained paraphraser (Hu et al., 2023).
- OUTFOX does the same through in-context prompting (Koike et al., 2024).
- GREATER uses token-level perturbations (2025).

**Each of these studies picks one source of hard examples and reports gains against attacks of that same kind.** A practitioner who wants to harden a detector cannot tell from the literature:

1. Which *source* of hard examples gives the most robustness per sample?
2. Does the robustness carry over to attack types the detector never saw?
3. What does hardening cost in false positives on human-written text?

Expensive RL attackers are only worth training if they beat cheap paraphrase or prompt baselines. That has never been tested under controlled conditions.

## 2. Gap (from the literature review)

| Prior work | Hard-example source | Detector retrained? | Compared sources? | Held-out attacks? |
|---|---|---|---|---|
| RADAR (Hu et al., NeurIPS 2023) | PPO paraphraser | yes (co-training) | no | partly |
| OUTFOX (Koike et al., AAAI 2024) | prompting | yes | no | no |
| Zhou et al. (LREC-COLING 2024) | adversarial perturbation | yes | no | no |
| GREATER (ACL 2025) | token perturbation | yes | no | no |
| Nicks et al. (ICLR 2024) | DPO generator | no | – | – |
| StealthRL / AuthorMist / SHADE (2025–26) | GRPO paraphraser | no | – | – |
| **This work** | **4 sources, equal budget** | **yes** | **yes** | **yes (RAID)** |

The review found no paper that compares these sources at an equal sample budget, tests on held-out attacks at a fixed FPR, *and* uses a frozen generator fine-tuned to evade the detector as a data source.

*Remaining check before claiming novelty:* the full lists of papers citing RADAR and OUTFOX (Semantic Scholar was rate-limited) and the PAN 2026 shared-task papers.

## 3. What we propose

An empirical study, not a new algorithm. All four arms share one detector, one data pool and one budget:

| Source | How the hard examples are made |
|---|---|
| **S0** none | Baseline detector |
| **S1** paraphrase | Rewrite AI text with an off-the-shelf paraphraser (DIPPER-style) |
| **S2** prompt | Ask the base LLM to "write like a human" (OUTFOX/SICO-style) |
| **S3** perturbation | Token or character edits (homoglyphs, synonym swaps; RAID-style) |
| **S4** RL attacker | A small LLM fine-tuned with PPO against the detector, then frozen and sampled |

Each arm adds the **same N** hard examples, labelled AI, to the detector's training set. All arms are evaluated on:
- the in-distribution test set
- the **RAID** attack families, none of which are used in training
- an RL attacker trained *after* hardening, to see whether hardening survives re-attack
- **human text**, to measure the false-positive cost

### Research questions and hypotheses

- **RQ1.** How much does each source reduce the base detector's TPR@1%FPR? *H1: S4 is the strongest attack on the detector it was trained against, but transfers less well than S1.*
- **RQ2 (main).** Which source, at equal N, gives the best robustness on held-out attacks? *H2: S4 gives the largest gain against RL-style attacks, while S1 generalises best overall. No single source dominates, so a mixture is best.*
- **RQ3.** What does hardening cost in false positives on human text, and in-distribution? *H3: perturbation-based hardening raises false positives the most.*
- **RQ4.** Does hardening survive a fresh attacker trained against the hardened detector? *H4: the gain shrinks but stays positive.*

Any outcome is publishable. If the cheap sources match S4, that alone is a useful practical finding.

### Why PPO, and why small models

- PPO is the algorithm in RADAR and in classic RLHF (Ziegler et al., 2019; Ouyang et al., 2022). Xu et al. (2024) show it remains competitive with DPO when tuned well. Using it keeps the comparison with RADAR direct.
- A GRPO variant is an optional ablation, since recent attacks use it.
- 0.5–1.5B models with LoRA keep the whole study reproducible on a single GPU. None of the prior RL attack papers offer that.

## 4. Draft abstract

> Detectors of machine-generated text are routinely evaded by paraphrasing, prompting and, most recently, generators fine-tuned with reinforcement learning against the detector itself. Adversarial training is the standard defence, but each prior study hardens a detector with a single kind of hard example and evaluates against the same kind, leaving open which source of hard examples actually yields robust detectors. We present a controlled, equal-budget comparison of four sources: paraphrases, human-style prompts, token-level perturbations, and samples from a small language model fine-tuned with Proximal Policy Optimization to evade the detector. Hardened detectors are evaluated on held-out attack families from the RAID benchmark, at a fixed 1% false-positive rate, on human-written text, and against a fresh attacker trained after hardening. *[Results to be added.]* The whole pipeline runs on a single GPU, and we release detector code and evaluation scripts but not attacker weights.

## 5. Draft introduction (outline with key sentences)

1. **Why detection matters.** LLM text is fluent enough that humans cannot reliably spot it (Ippolito et al., 2020). Detectors range from statistical tools (GLTR; Gehrmann et al., 2019) and zero-shot methods (DetectGPT, Fast-DetectGPT, Binoculars) to trained classifiers (Solaiman et al., 2019).
2. **Detectors break.** Paraphrasing (Krishna et al., 2023; Sadasivan et al., 2023), prompting (Lu et al., SICO) and optimised generators (Nicks et al., 2024; StealthRL; AuthorMist) all evade them. RAID (Dugan et al., 2024) shows widespread failure under 11 attack types.
3. **The defence is adversarial training, studied piecemeal.** RADAR, OUTFOX, GREATER and Zhou et al. each use one source of hard examples.
4. **Our question.** Which source should a practitioner use, and is RL worth its cost?
5. **Contributions:**
   - An equal-budget comparison of four hard-example sources.
   - An evaluation on held-out RAID attacks at a fixed FPR, including the false-positive cost.
   - A re-attack test of whether the robustness lasts.
   - An open, single-GPU pipeline.

## 6. Scope and limits

- English only, essay/news domain, and small models (≤1.5B attacker, DistilBERT/RoBERTa detector).
- Results may not hold for large frontier generators. This will be stated in the paper.
- Ethics: attacker weights are not released. The work is framed and reported for defence.

## 7. Relation to earlier work by the author

This work grows out of an earlier course project with K. Tejo Vardhan and N. K. Singh ("Enhancing AI Text Generation to Surpass Detection: A PPO Reinforcement Learning Approach"), which proposed a PPO attacker but never fully implemented it. The earlier project should be cited, and authorship discussed with the co-authors.

## 8. Key references

**Verified [V] (ID, authors and venue confirmed):**
- Schulman et al. 2017. Proximal Policy Optimization Algorithms. arXiv:1707.06347 [V]
- Ziegler et al. 2019. Fine-Tuning Language Models from Human Preferences. arXiv:1909.08593 [V]
- Ouyang et al. 2022. Training language models to follow instructions with human feedback. NeurIPS. arXiv:2203.02155 [V]
- Gehrmann, Strobelt, Rush 2019. GLTR. ACL Demos. doi:10.18653/v1/P19-3019 [V]
- Solaiman et al. 2019. Release Strategies and the Social Impacts of Language Models. arXiv:1908.09203 [V]
- Ippolito et al. 2020. Automatic Detection of Generated Text is Easiest when Humans are Fooled. ACL. arXiv:1911.00650 [V]
- Krishna et al. 2023. Paraphrasing evades detectors of AI-generated text… (DIPPER). NeurIPS. arXiv:2303.13408 [V]
- Sadasivan et al. 2023. Can AI-Generated Text be Reliably Detected? TMLR. arXiv:2303.11156 [V]
- Hu, Chen, Ho 2023. RADAR. NeurIPS. arXiv:2307.03838 [V]
- Koike, Kaneko, Okazaki 2024. OUTFOX. AAAI. arXiv:2307.11729 [V]
- Lu et al. 2024. SICO. TMLR. arXiv:2305.10847 [V]
- Zhou, He, Sun 2024. Humanizing Machine-Generated Content. LREC-COLING. arXiv:2404.01907 [V]
- Nicks et al. 2024. Language Model Detectors Are Easily Optimized Against. ICLR. proceedings.iclr.cc hash 1f9f07df0992ce21698d800eaa891bd8 (no arXiv ID found) [V]
- GREATER 2025. ACL (Main). arXiv:2502.12734 [V]
- Ranganath, Ramesh 2026. StealthRL. PlurVA-LLM workshop (workshop paper, not main track). arXiv:2602.08934 [V]
- Dugan et al. 2024. RAID. ACL. doi:10.18653/v1/2024.acl-long.674 [V]
- Li et al. 2024. MAGE. ACL. doi:10.18653/v1/2024.acl-long.3 [V]
- Xu et al. 2024. Is DPO Superior to PPO for LLM Alignment? ICML. arXiv:2404.10719 [V]
- Deng, Raffel 2023. Reward-Augmented Decoding. EMNLP. arXiv:2310.09520 [V]
- Baheti et al. 2024. Leftover Lunch (A-LoL). ICLR. arXiv:2305.14718 [V]
- Li et al. 2024. TOLE: RL with Token-level Feedback for Controllable Text Generation. Findings of NAACL. arXiv:2403.11558 [V]

For the full lists, including DetectGPT, Fast-DetectGPT, Binoculars, DPO, GRPO and RLOO, see `notes/lit/foundations.md`, `attacks.md` and `robust_detectors.md`.

### Corrections to the old proposal's references
- "Ouyang et al. 2023, Fine-Tuning LMs from Human Preferences" merges two papers. It should be Ziegler et al. 2019 *and* Ouyang et al. 2022.
- "Kim et al. 2023, token-level feedback" should be Li et al., Findings of NAACL 2024.
- RAD has two authors, Deng and Raffel (EMNLP 2023).
- A-LoL is Baheti et al. (ICLR 2024).

## 9. Next research steps (before any experiments)

1. Read RADAR, Nicks et al., OUTFOX and RAID in full, and write half a page on each in `notes/`.
2. Re-run the Semantic Scholar citation search for RADAR and OUTFOX, and skim the PAN 2026 overview.
3. Confirm the venues of the [V-id] entries.
4. Agree the framing and the four arms with your supervisor.
5. Then update PLAN.md (add the S3 perturbation arm) and start Phase 2.
