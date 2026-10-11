# robust ai-text detectors: adversarial training and augmentation

survey date 2026-12-21. checked against arxiv, neurips, iclr and acl anthology pages via web search. i did not read the full pdfs. anything marked UNVERIFIED should be checked before it is cited.

## 1. RADAR
- authors: Xiaomeng Hu, Pin-Yu Chen, Tsung-Yi Ho
- title: RADAR: Robust AI-Text Detection via Adversarial Learning
- venue: NeurIPS 2023. arXiv:2307.03838
- method: a paraphraser and a detector are trained against each other. the paraphraser is updated with **PPO**, using the detector's score as its reward. the detector is trained on human text, original AI text and paraphrased AI text.
- numbers: tested on 8 LLMs (Pythia, Dolly 2.0, Palmyra, Camel, GPT-J, Dolly 1.0, LLaMA, Vicuna) and 4 datasets. the paper says it beats baselines, especially under paraphrasing. exact AUROC values: UNVERIFIED.
- training attack source: its own PPO paraphraser. evaluation: unseen paraphrasers, including DIPPER and GPT-3.5 paraphrasing.
- relevance: this is the closest prior work. an RL generator already supplies detector training data here, but only within a co-training loop. it is not compared against other data sources at an equal budget.

## 2. OUTFOX
- authors: Ryuto Koike, Masahiro Kaneko, Naoaki Okazaki
- title: OUTFOX: LLM-Generated Essay Detection Through In-Context Learning with Adversarially Generated Examples
- venue: AAAI 2024. arXiv:2307.11729
- method: both the detector and the attacker are LLMs that learn only through in-context learning, with no weight updates. the attacker writes harder essays using the detector's labels as examples. the detector then uses those essays as in-context examples.
- numbers: on attacked text the detector gains up to +41.3 F1. the attacker cuts existing detectors by up to -57.0 F1 versus a paraphrase baseline. the detector reaches 96.9 F1 on non-attacked text. dataset: 15,400 essay triplets from the Kaggle Feedback Prize data.
- training attack source: prompt-based (in-context) attacker. evaluation: its own attacker plus a paraphrase attack.

## 3. DIPPER / retrieval defense
- authors: Kalpesh Krishna, Yixiao Song, Marzena Karpinska, John Wieting, Mohit Iyyer (author list from memory: UNVERIFIED)
- title: Paraphrasing evades detectors of AI-generated text, but retrieval is an effective defense
- venue: NeurIPS 2023. arXiv:2303.13408
- method: an 11B paraphraser (DIPPER) with controllable lexical diversity and reordering. the defense is retrieval over stored generations, not retraining.
- numbers: DetectGPT falls from 70.3% to 4.6% detection at 1% FPR. retrieval over 15M generations catches 80–97% of paraphrased text at 1% FPR.
- training source: none, since no detector is retrained. evaluation: DIPPER against watermarking, GPTZero, DetectGPT and the OpenAI classifier.

## 4. DPO evasion
- authors: Charlotte Nicks, Eric Mitchell, Rafael Rafailov, Archit Sharma, Christopher D. Manning, Chelsea Finn, Stefano Ermon
- title: Language Model Detectors Are Easily Optimized Against
- venue: ICLR 2024. arXiv ID: UNVERIFIED
- method: the detector's "humanness" score is used to build preference pairs, then the LLM is fine-tuned with DPO under a KL constraint.
- numbers: Llama-2-7B, under one day of fine-tuning. OpenAI RoBERTa-large AUROC falls from 0.84 to 0.63, and to 0.30 with a larger perplexity budget. the evasion transfers to detectors not used in training.
- training source: an RL-style (DPO) generator, used as an attack only. whether the paper retrains a detector on the DPO outputs is UNVERIFIED. the search snippets show no retraining.

## 5. StealthRL
- authors: UNVERIFIED (arXiv 2602.08934, 2026)
- title: StealthRL: Reinforcement Learning Paraphrase Attacks for Multi-Detector Evasion of AI-Text Detectors
- venue: arXiv preprint 2026. peer-review status: UNVERIFIED
- method: a GRPO plus LoRA paraphrase policy on Qwen3-4B, trained against an ensemble of detectors. the reward combines evasion with meaning preservation.
- numbers: AUROC falls from 0.79 to 0.43 across 4 detectors. that figure comes from a third-party page: UNVERIFIED. attacks transfer to 2 held-out detectors.
- training source: an RL paraphraser (attack side). evaluation: 6 settings M0–M5 on the MAGE test pool, against RoBERTa, Fast-DetectGPT, Binoculars and MAGE. the paper discusses adversarial training only as a possible defense. a systematic retraining study: UNVERIFIED.

## 6. Adversarial Paraphrasing
- authors: UNVERIFIED. arXiv:2506.07001 (2025)
- title: Adversarial Paraphrasing: A Universal Attack for Humanizing AI-Generated Text
- method: paraphrasing guided by a detector. guidance from one detector lowers detection by all the others, RADAR included.
- training source: none, since this is attack-only. it shows that RADAR's adversarial training does not protect against a guided paraphraser.

## 7. Are AI-Generated Text Detectors Robust to Adversarial Perturbations?
- arXiv:2406.01179 (Huang et al., ACL 2024). authors, venue and the SCRN method details: UNVERIFIED
- the paper reportedly proposes a siamese calibrated reconstruction network that is robust to character- and word-level perturbations: UNVERIFIED

## 8. RAID
- authors: Liam Dugan et al. (full list UNVERIFIED)
- title: RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors
- venue: ACL 2024 (long), pages 12463–12492. arXiv:2405.07940
- content: over 6M generations, 11 models, 8 domains, 11 adversarial attacks, 4 decoding strategies, and 12 detectors evaluated. detectors are easily fooled by attacks and by changes in sampling.
- relevance: the natural source of held-out attack types for an evaluation split, for example training on one family and testing on the others.

## 9. Human–AI co-authorship detection
- arXiv:2611.01427 (2026). authors and venue: UNVERIFIED
- title: Towards Fine-grained and Robust Detection of Human–AI Co-authorship
- method: augments training data with DIPPER paraphrases, applied once or twice. gains are consistent, but marginal beyond one augmentation step.
- training source: DIPPER. evaluation: also DIPPER, so this is **not** a held-out attack.

## 10. Attacking Only Half the Data
- arXiv:2610.18151 (2026). authors and venue: UNVERIFIED
- title: Attacking Only Half the Data: Two-Sided Evaluation of AI-Text Detector Robustness
- point: DIPPER can raise AUROC for some detectors while lowering detection at fixed thresholds. attacks also make human text look AI-like.
- implication: report TPR at a fixed FPR, such as 1%, as well as AUROC, and attack human text too.

## other names to check (not yet verified)
- Sadasivan et al. 2023, "Can AI-Generated Text be Reliably Detected?" (recursive paraphrasing)
- MAGE / DeepfakeTextDetect (Li et al. 2023/2024)
- Proxy attacks, "Humanizing the Machine" (arXiv 2410.19230)

## Gap analysis
- **using an RL-trained generator as a source of detector training data has been done.** RADAR does exactly this with PPO. so "PPO attacker used to harden a detector" is not new by itself, and the project must not claim it is.
- prompt-based adversarial data has also been done (OUTFOX), and so has paraphrase augmentation (RADAR's evaluation and the 2611.01427 paper).
- **i found no paper that directly compares these three sources against each other**: paraphrase (DIPPER-style), prompt-based (OUTFOX-style) and RL-trained (PPO/GRPO). by directly i mean the same base detector and **the same number of adversarial training samples**, evaluated on **held-out attack families**, for example the RAID attacks or StealthRL and the Adversarial Paraphrasing attack.
  - RADAR compares itself only against detectors that were not adversarially trained.
  - OUTFOX compares only with a paraphrase attack, not with paraphrase-trained detectors at a matched budget.
  - the 2611.01427 paper trains and tests on the same attack.
- caveat: this is based on a web search plus abstracts and snippets, not a full systematic review. the 2025–2026 literature is moving fast. before claiming novelty, search Semantic Scholar for papers citing RADAR and OUTFOX.
- the defensible contribution is therefore an **equal-budget controlled comparison of adversarial data sources for detector hardening, with held-out attack evaluation and fixed-FPR metrics**. it is an empirical study, not a new method. that fits the project's goal of doing the hard work on a known use case.

## Gap confirmation
search done 2026-12-21. Semantic Scholar's citation API refused the request (HTTP 429), so i could not get the full lists of papers citing RADAR and OUTFOX. i searched keywords instead: adversarial data augmentation, hard negative + machine-generated text, adversarial training source comparison, RL evasion 2025–2026.

### StealthRL check
- StealthRL: the arXiv abstract gives the authors as Suraj Ranganath and Atharv Ramesh. its headline number is **mean TPR at 1% FPR down to 0.024**. the abstract does not give the "AUROC 0.79 to 0.43" figure, so treat that figure as UNVERIFIED and do not cite it. the abstract does not say whether any detector is retrained on its outputs.

### new related work found
- **GREATER**: Yuanfan Li, Zhaohan Zhang, Chengzhengxu Li, Chao Shen, Xiaoming Liu. "Iron Sharpens Iron: Defending Against Attacks in Machine-Generated Text Detection with Adversarial Training". ACL 2025 (per arXiv). arXiv:2502.12734.
  - the adversary perturbs tokens in embedding space and is co-trained with the detector.
  - evaluated on 10 perturbation strategies and 6 adversarial attacks. the abstract reports attack success rate down 0.67% versus SOTA defenses.
  - it uses a single source (its own token-level adversary). it does not compare data sources.
- **Zhou, He, Sun**: "Humanizing Machine-Generated Content: Evading AI-Text Detection through Adversarial Attack". COLING 2024. arXiv:2404.01907.
  - perturbation attacks, plus iterative adversarial learning to improve the detector.
  - single source. which attacks were used for training and which for testing: UNVERIFIED.
- **AuthorMist** (arXiv:2503.08716). RL paraphraser against detectors. attack only. authors UNVERIFIED.
- **Detector-Evasive LLM Paraphrasing via Constrained Policy Optimization** (arXiv:2606.00392). RL attack only. details UNVERIFIED.
- **MASH** (arXiv:2601.08564). style humanization attack. UNVERIFIED.
- **SHADE / Team DArgk at ELOQUENT 2026** (arXiv:2609.22221). GRPO evasion against a surrogate detector. found that evasion often comes from simplifying the language. attack only.
- **PADBen** (arXiv:2511.00416). benchmark of paraphrase attacks. evaluation only.
- **PAN 2026 Voight-Kampff notebooks** (CEUR-WS Vol-4283). some teams train on mixtures of adversarially augmented data with per-attack reweighting.
  - these are engineering systems, not controlled comparisons of data sources. details UNVERIFIED.
- **DeBERTa-ConPara** (AACL 2026). negative results for paraphrase augmentation plus contrastive learning. details UNVERIFIED.

### verdict: **partially covered, but the core comparison is open**
- covered:
  - co-training with one adversary per paper: RADAR with PPO, OUTFOX with prompting, GREATER with token perturbation, Zhou et al. with perturbation.
  - single-source augmentation: DIPPER (2611.01427).
  - many RL evasion attacks with no detector retraining: StealthRL, AuthorMist, SHADE, CPO paraphrasing, Nicks et al. with DPO.
- partially covered:
  - PAN 2026 systems mix several augmentation sources, but with no equal-budget ablation.
  - RADAR does use an RL generator as its data source, but its generator is a paraphraser trained inside a co-training loop.
- not found, so still open:
  - a controlled study with the same detector and the same number of adversarial samples, comparing paraphrase, prompt-based, perturbation and RL-trained-generator data, evaluated on held-out attack families (RAID / StealthRL / Adversarial Paraphrasing) at a fixed FPR.
  - using a fine-tuned **generator** trained to evade the detector (Nicks-style DPO or PPO on the generator itself, not a paraphraser) as frozen training data for detector hardening.
- remaining risk:
  - i could not fetch the citation lists, and the PAN 2026 notebooks may contain partial ablations.
  - re-run the Semantic Scholar citation query when the rate limit clears, and skim the PAN 2026 overview paper.

## Gap confirmation 2
search done 2026-12-21. semantic scholar citations endpoint still returned HTTP 429 on retry for RADAR and OUTFOX so full citing lists were not obtained. fell back to keyword search on arXiv and web.

- venues confirmed: see tags in PROPOSAL.md section 8 and foundations.md. nicks et al has no arXiv id found (arXiv 2505.14608 is a different paper, soto et al). iclr 2024 proceedings page confirmed.
- PAN 2026 overview: arXiv:2602.09147 (five tasks, voight-kampff detection runs builder-breaker with ELOQUENT, baselines svm compression binoculars). task results overview is ceur-ws vol 4283, not read in full. one participant notebook (ceur-ws vol 4283 paper422) trains on 22 llms and frames detection as game against an attacker, no controlled source comparison.
- closest papers: GREATER (single token level adversary), StealthRL (attack transfer tests), RADAR (paraphraser vs detector), Zhou et al. none compare adversarial data sources at equal budget.
- verdict: gap holds as of this search. no paper found comparing sources of adversarial training data (paraphrase vs rl generator vs prompted llm) at equal budget. caveat is that citing lists were not read so a late 2026 paper could be missed. recheck once S2 rate limit clears or with an api key.
