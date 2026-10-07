# attacks and evasion against machine-generated-text detectors (2023 to 2026)

survey date 2026-12-21. sources were checked with web search against arxiv, the acl anthology, and the iclr and neurips proceedings. anything i could not confirm is marked UNVERIFIED.

legend
- trains gen = whether a generator or paraphraser is trained against a detector, and with which algorithm
- improves det = whether the attack outputs are used to make a detector stronger

---

## A. training-based attacks (RL / preference optimisation against a detector)

### RADAR: Robust AI-Text Detection via Adversarial Learning (most important prior work)
- authors: Xiaomeng Hu, Pin-Yu Chen, Tsung-Yi Ho
- venue: NeurIPS 2023 (main track). arXiv 2307.03838. code at github.com/IBM/RADAR
- method: a paraphraser and a detector are trained against each other. The paraphraser is updated with **PPO**, using the detector's score as its reward. The detector, which is RoBERTa-large, is then retrained on human text, original AI text and paraphrased AI text. The loop repeats until validation AUROC stops improving. Across 8 LLMs and 4 datasets, RADAR was the most robust of the six existing detectors it was compared with.
- trains gen: YES, with PPO. improves det: YES, and that is the whole point of the paper.
- note: this is close to the "PPO-trained attackers as a tool for building stronger detectors" framing. Any new contribution has to state clearly how it differs from RADAR.

### Language Model Detectors Are Easily Optimized Against
- authors: Charlotte Nicks, Eric Mitchell, Rafael Rafailov, Archit Sharma, Christopher D. Manning, Chelsea Finn, Stefano Ermon
- venue: ICLR 2024. An earlier version appeared at the NeurIPS 2023 SoLaR workshop. arXiv ID UNVERIFIED (proceedings hash 1f9f07df0992ce21698d800eaa891bd8)
- method: the detector's "human-ness" score is used as a reward under a KL constraint, optimised with a simple **DPO** pipeline. Fine-tuning Llama-2-7B for under a day pushed the AUROC of the OpenAI RoBERTa-large detector as low as 0.30. The evasion transferred to detectors that were not used in training.
- trains gen: YES, with DPO (an RL reward framed as preference pairs). improves det: NO. The authors advise against relying on detectors.

### Language Models Optimized to Fool Detectors Still Have a Distinct Style (And How to Change It)
- arXiv 2505.14608 (2025). authors and venue UNVERIFIED
- method: shows that models optimised to evade detectors, in the Nicks et al. style, still carry a stylistic signature that style-based detectors can pick up. It also proposes a way to change that signature. Details UNVERIFIED.
- trains gen: yes (details UNVERIFIED). improves det: partly, since it is a style-detector analysis.

### Stress-testing Machine Generated Text Detection: Shifting Language Models Writing Style to Fool Detectors
- authors: Andrea Pedrotti et al. (seven authors in total; the full list is UNVERIFIED)
- venue: Findings of ACL 2025, pp. 3010-3031. arXiv 2505.24523. code at github.com/gpucce/control_mgt
- method: uses **DPO** to shift machine-generated text toward human style. The preference pairs are guided by linguistic features (ProfilingUD features ranked by an SVM). Detectors turn out to rely on linguistic shortcuts, and the outputs are offered as a harder benchmark.
- trains gen: YES, with DPO. improves det: indirectly. It proposes the data as a robustness benchmark, but does not retrain a detector on it (UNVERIFIED).

### AuthorMist: Evading AI Text Detectors with Reinforcement Learning
- authors: Isaac David, Arthur Gervais
- venue: arXiv preprint 2503.08716, March 2025. Framed as text privacy.
- method: a small LLM (one source says 3B, another 1B, so the size is UNVERIFIED) is fine-tuned with **GRPO**. The reward comes from commercial detector APIs: GPTZero, WinstonAI and Originality.ai. The paper reports semantic similarity above 0.94 together with high evasion. That GRPO is the algorithm comes from a secondary source, so it is partly UNVERIFIED.
- trains gen: YES, with GRPO. improves det: NO.

### StealthRL: Reinforcement Learning Paraphrase Attacks (title partly UNVERIFIED)
- authors: Suraj Ranganath, Atharv Ramesh (UC San Diego). Whether there are more authors is UNVERIFIED.
- venue: arXiv 2602.08934, 2026
- method: Qwen3-4B with LoRA is trained with **GRPO** against an ensemble of several detectors. The reward combines evasion and semantic preservation. It reports a mean TPR@1%FPR of about 0.001 across three detector architectures, with transfer to a held-out detector. It argues that adversarial training as a defence does not scale well.
- trains gen: YES, with GRPO. improves det: NO. It is framed as an evaluation protocol.

### Detector-Evasive LLM Paraphrasing via Constrained Policy Optimization (DEPO)
- authors: UNVERIFIED
- venue: arXiv 2606.00392, 2026
- method: Lagrangian primal-dual RL with a **GRPO-style** group update. Semantic preservation is a hard constraint rather than a term in a scalar reward.
- trains gen: YES, with constrained GRPO. improves det: NO (UNVERIFIED)

### Residuals of Humanity: AI Detection Evasion via GRPO Fine-Tuning (SHADE, Team DArgk, ELOQUENT 2026)
- authors: UNVERIFIED
- venue: ELOQUENT lab 2026 (CLEF) shared-task paper. arXiv 2609.22221
- method: **GRPO** against a surrogate detector based on the PAN 2025 mdok system. It reaches 98.5% evasion of the surrogate, but this only partly transfers to the unseen evaluation classifiers. It finds that LoRA is much less effective than full fine-tuning in this setting.
- trains gen: YES, with GRPO. improves det: NO

---

## B. paraphrase attacks

### Paraphrasing evades detectors of AI-generated text, but retrieval is an effective defense (DIPPER)
- authors: Kalpesh Krishna, Yixiao Song, Marzena Karpinska, John Wieting, Mohit Iyyer (from memory, UNVERIFIED)
- venue: NeurIPS 2023. arXiv 2303.13408 (UNVERIFIED by search)
- method: an 11B T5-XXL paraphraser with controllable lexical and order diversity. It cuts DetectGPT accuracy from about 70% to about 4.6% at 1% FPR, and it breaks watermarks. As a defence it proposes retrieval over the API provider's own generations.
- trains gen: the paraphraser is supervised, not trained against a detector. improves det: proposes the retrieval defence.

### Can AI-Generated Text be Reliably Detected?
- authors: Vinu Sankar Sadasivan, Aounon Kumar, Sriram Balasubramanian, Wenxiao Wang, Soheil Feizi (from memory, UNVERIFIED)
- venue: arXiv 2303.11156. The TMLR or other venue is UNVERIFIED.
- method: recursive paraphrasing breaks watermarking, zero-shot and trained detectors. It gives a theoretical bound showing that the best possible detector AUROC shrinks as the total variation between the human and machine distributions shrinks. It also shows spoofing attacks.
- trains gen: NO. improves det: NO

---

## C. prompt-based and word-level attacks

### Large Language Models can be Guided to Evade AI-Generated Text Detection (SICO)
- authors: Ning Lu, Shengcai Liu, Rui He, Qi Wang, Yew-Soon Ong, Ke Tang
- venue: TMLR 05/2024. arXiv 2305.10847
- method: substitution-based in-context optimisation. In-context examples are edited at the word and sentence level, guided by a proxy detector. There is no fine-tuning. AUC drops by about 0.5 on average across six detectors.
- trains gen: NO (prompt optimisation). improves det: NO

### Humanizing Machine-Generated Content: Evading AI-Text Detection through Adversarial Attack
- authors: Ying Zhou, Ben He, Le Sun
- venue: LREC-COLING 2024, pp. 8427-8437. arXiv 2404.01907
- method: a word-level adversarial perturbation attack against detectors, in both white-box and black-box settings. It also tests adversarial training of the detector, which helps but does not stay robust to dynamic attacks (detail from memory, UNVERIFIED).
- trains gen: NO (perturbation). improves det: YES, partly, through adversarial training.

### Humanizing the Machine: Proxy Attacks to Mislead LLM Detectors
- authors: Tianchun Wang, Yuanzhou Chen, Zichuan Liu, Zhanwen Chen, Haifeng Chen, Xiang Zhang, Wei Cheng
- venue: ICLR 2025. arXiv 2410.19230
- method: an RL-fine-tuned small humanized proxy model, with its preference reward set by a detector, steers the source LLM's decoding at inference time. This makes the output look human to detectors while keeping quality. The exact algorithm is UNVERIFIED but is reported to be DPO.
- trains gen: YES. A proxy is trained, probably with DPO (UNVERIFIED). improves det: NO

---

## D. defence side that uses humanised or attack data

### DAMAGE: detecting adversarially modified AI-generated text (title UNVERIFIED)
- venue: GenAIDetect workshop at COLING 2025 (aclanthology 2025.genaidetect-1.9). Authors UNVERIFIED.
- method: a detector made robust to commercial humanisers, including humanisers unseen in training, through data augmentation.
- trains gen: NO. improves det: YES

---

## What is still open

1. **RADAR is the only clear PPO attacker-and-detector co-training loop.** It came out in 2023 with RoBERTa-large and older generators. Nobody has redone it with modern generators, GRPO or PPO side by side, or modern zero-shot detectors such as Binoculars and Fast-DetectGPT, or tested it on the RAID benchmark.
2. **The 2025-2026 RL attacks are attack-only.** StealthRL, AuthorMist, DEPO and SHADE all train against detectors with GRPO, but none of them feed their outputs back to retrain the detector. Closing that loop is open.
3. **There is no controlled comparison of PPO, GRPO and DPO** under the same detector reward, the same compute and the same semantic constraint.
4. **Transfer is weak and not well characterised.** SHADE gets surrogate evasion without transfer, while StealthRL reports good transfer. Nobody has systematically studied which reward design (single detector, ensemble, or constraint) gives attacks that transfer, or detectors that stay robust after retraining.
5. **Style residue.** 2505.14608 shows that optimised attackers leave a stylistic signature. Whether a detector retrained on PPO-attack data learns that residue or a shortcut has not been measured.
6. **Cost of robustness.** Little work reports how much false positives on human text, especially non-native English writing, increase after adversarial retraining.
7. **Small-compute regime.** Most work uses 3B to 13B models on large GPUs. A reproducible sub-1B or 1B to 3B setup that runs on a single GPU is missing, which suits an MSc project.

These gaps support a defensible MSc framing: a reproducible, small-scale RADAR-style loop using a modern PPO/GRPO attacker, a multi-detector reward and a semantic constraint, measuring detector robustness, transfer and false positives after retraining. It is "doing the hard work" on an existing use case rather than inventing a new method.
