# foundations lit survey

status key: V = id title authors confirmed by web search. V-id = id title authors confirmed but venue not confirmed. UNVERIFIED = do not cite until checked.

## a detectors

| # | authors | title | venue year | id | relevance | st |
|---|---|---|---|---|---|---|
| 1 | Sebastian Gehrmann, Hendrik Strobelt, Alexander M. Rush | GLTR: Statistical Detection and Visualization of Generated Text | ACL 2019 demos | arXiv 1906.04043 / 10.18653/v1/P19-3019 | token rank features, the earliest zero-shot baseline || V |
| 2 | Irene Solaiman, Miles Brundage, Jack Clark, Amanda Askell, Ariel Herbert-Voss, Jeff Wu, Alec Radford, et al. | Release Strategies and the Social Impacts of Language Models | OpenAI tech report 2019 | arXiv 1908.09203 | source of the roberta gpt2 output detector, the supervised baseline || V |
| 3 | Eric Mitchell, Yoonho Lee, Alexander Khazatsky, Christopher D. Manning, Chelsea Finn | DetectGPT: Zero-Shot Machine-Generated Text Detection using Probability Curvature | ICML 2023 | arXiv 2301.11305 | curvature zero-shot detector, a reward or target for the attacker || V |
| 4 | Guangsheng Bao, Yanbin Zhao, Zhiyuan Teng, Linyi Yang, Yue Zhang | Fast-DetectGPT: Efficient Zero-Shot Detection of Machine-Generated Text via Conditional Probability Curvature | ICLR 2024 | arXiv 2310.05130 | cheap zero-shot detector, practical as a PPO reward || V |
| 5 | Abhimanyu Hans, Avi Schwarzschild, Valeriia Cherepanova, Hamid Kazemi, Aniruddha Saha, Micah Goldblum, Jonas Geiping, Tom Goldstein | Spotting LLMs With Binoculars: Zero-Shot Detection of Machine-Generated Text | ICML 2024 | arXiv 2401.12070 | strong zero-shot detector to test transfer of the attacks || V |
| 6 | Vivek Verma, Eve Fleisig, Nicholas Tomlin, Dan Klein | Ghostbuster: Detecting Text Ghostwritten by Large Language Models | NAACL 2024 | arXiv 2305.15047 | feature-based supervised detector, robustness baseline || V |
| 7 | John Kirchenbauer, Jonas Geiping, Yuxin Wen, Jonathan Katz, Ian Miers, Tom Goldstein | A Watermark for Large Language Models | ICML 2023 | arXiv 2301.10226 | watermarking alternative, out of scope but must be discussed || V |
| 8 | Ruixiang Tang, Yu-Neng Chuang, Xia Hu | The Science of Detecting LLM-Generated Texts | arXiv 2023 (CACM 2024 UNVERIFIED) | arXiv 2303.07205 | survey || V |
| 9 | Junchao Wu, Shu Yang, Runzhe Zhan, Yulin Yuan, Lidia S. Chao, Derek F. Wong | A Survey on LLM-Generated Text Detection: Necessity, Methods, and Future Directions | Computational Linguistics 2025 | arXiv 2310.14724 | broad survey, same group as DetectRL || V |
| 10 | Vinu Sankar Sadasivan, Aounon Kumar, Sriram Balasubramanian, Wenxiao Wang, Soheil Feizi | Can AI-Generated Text be Reliably Detected? | TMLR 2023 | arXiv 2303.11156 | recursive paraphrase attack, motivates the problem | V |
| 11 | Kalpesh Krishna, Yixiao Song, Marzena Karpinska, John Wieting, Mohit Iyyer | Paraphrasing evades detectors of AI-generated text, but retrieval is an effective defense | NeurIPS 2023 | arXiv 2303.13408 | DIPPER paraphraser, the main non-RL attack baseline || V |

## b benchmarks and datasets

| # | authors | title | venue year | id | attacks | hf data | st |
|---|---|---|---|---|---|---|---|
| 1 | Liam Dugan, Alyssa Hwang, Filip Trhlik, Josh Magnus Ludan, Andrew Zhu, Hainiu Xu, Daphne Ippolito, Chris Callison-Burch | RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors | ACL 2024 | arXiv 2405.07940 / 10.18653/v1/2024.acl-long.674 | 11 attacks: whitespace homoglyph number swap article deletion insert paragraphs upper-lower swap zero-width space misspelling paraphrase synonym alternative spelling, plus repetition penalty and decoding variants | yes liamdugan/raid || V |
| 2 | Junchao Wu, Runzhe Zhan, Derek F. Wong, Shu Yang, Xinyi Yang, Yulin Yuan, Lidia S. Chao | DetectRL: Benchmarking LLM-Generated Text Detection in Real-World Scenarios | NeurIPS 2024 D&B | arXiv 2410.23746 | prompt attacks, paraphrase attacks, perturbation attacks, data mixing | github NLP2CT/DetectRL, hf mirror UNVERIFIED | V |
| 3 | Yafu Li, Qintong Li, Leyang Cui, Wei Bi, Zhilin Wang, Longyue Wang, Linyi Yang, Shuming Shi, Yue Zhang | MAGE: Machine-generated Text Detection in the Wild (first titled Deepfake Text Detection in the Wild) | ACL 2024 | arXiv 2305.13242 / 10.18653/v1/2024.acl-long.3 | out-of-distribution testbeds, paraphrased gpt-4 test set | yes yaful/MAGE (older yaful/DeepfakeTextDetect) || V |
| 4 | Yuxia Wang, Jonibek Mansurov, Petar Ivanov, et al., Preslav Nakov | M4: Multi-generator, Multi-domain, and Multi-lingual Black-Box Machine-Generated Text Detection | EACL 2024 pp 1369-1407 | arXiv 2305.14902 | no explicit attacks, cross generator domain language shift | github mbzuai-nlp/M4, hf UNVERIFIED || V |
| 5 | Xinlei He, Xinyue Shen, Zeyuan Chen, Michael Backes, Yang Zhang | MGTBench: Benchmarking Machine-Generated Text Detection | ACM CCS 2024 | arXiv 2303.14822 | paraphrase and perturbation adversarial attacks | hf UNVERIFIED | UNVERIFIED not found in search |
| 6 | 2025 to 2026 | no new dedicated robustness benchmark found in extended search, RAID remains the reference | - | - | - | - | searched |
| 7 | GenAI Content Detection workshop organisers | GenAI Content Detection Task 3: Cross-Domain Machine-Generated Text Detection (shared task on RAID with adversarial attacks) | COLING 2025 workshop | arXiv 2501.08913 | RAID attacks, best 97.7 with attacks | raid data | V |

related 2025-26 attack and robustness papers seen in search, not yet read: 2501.18998 embedding attack on fast-detectgpt, 2510.02319 modeling the attack, 2509.18880 diveye, 2606.31074 triospect, 2610.00883 deberta-conpara, 2612.16010 dr-detect. all UNVERIFIED beyond title and id

## c rl for llms

| # | authors | title | venue year | id | relevance | st |
|---|---|---|---|---|---|---|
| 1 | John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, Oleg Klimov | Proximal Policy Optimization Algorithms | arXiv 2017 | arXiv 1707.06347 | the core algorithm || V |
| 2 | Daniel M. Ziegler, Nisan Stiennon, Jeffrey Wu, Tom B. Brown, Alec Radford, Dario Amodei, Paul Christiano, Geoffrey Irving | Fine-Tuning Language Models from Human Preferences | arXiv 2019 | arXiv 1909.08593 | ppo plus kl penalty to a reference lm, our exact recipe | V |
| 3 | Long Ouyang, Jeff Wu, Xu Jiang, Diogo Almeida, Carroll L. Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al., Ryan Lowe | Training language models to follow instructions with human feedback | NeurIPS 2022 | arXiv 2203.02155 | InstructGPT rlhf pipeline || V |
| 4 | Leandro von Werra, Younes Belkada, Lewis Tunstall, Edward Beeching, Tristan Thrush, Nathan Lambert, Shengyi Huang, Kashif Rasul, Quentin Gallouédec | TRL: Transformers Reinforcement Learning | software, GitHub 2020 onward | github.com/huggingface/trl | the ppo trainer we use || V |
| 5 | Rafael Rafailov, Archit Sharma, Eric Mitchell, Stefano Ermon, Christopher D. Manning, Chelsea Finn | Direct Preference Optimization: Your Language Model is Secretly a Reward Model | NeurIPS 2023 | arXiv 2305.18290 | offline alternative, ablation candidate || V |
| 6 | Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, et al., Daya Guo | DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models | arXiv 2024 | arXiv 2402.03300 | introduces GRPO, critic-free, cheaper on an m2 || V |
| 7 | Arash Ahmadian, Chris Cremer, Matthias Gallé, Marzieh Fadaee, Julia Kreutzer, Olivier Pietquin, Ahmet Üstün, Sara Hooker | Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs | ACL 2024 | arXiv 2402.14740 | RLOO, simpler baseline vs ppo || V |
| 8 | Shusheng Xu, Wei Fu, Jiaxuan Gao, Wenjie Ye, Weilin Liu, Zhiyu Mei, Guangju Wang, Chao Yu, Yi Wu | Is DPO Superior to PPO for LLM Alignment? A Comprehensive Study | ICML 2024 | arXiv 2404.10719 | justifies choosing ppo || V |
| 9 | Leo Gao, John Schulman, Jacob Hilton | Scaling Laws for Reward Model Overoptimization | ICML 2023 | arXiv 2210.10760 | reward hacking vs kl, key risk when the detector is the reward || V |
| 10 | Nisan Stiennon, Long Ouyang, Jeff Wu, Daniel M. Ziegler, Ryan Lowe, Chelsea Voss, Alec Radford, Dario Amodei, Paul Christiano | Learning to summarize from human feedback | NeurIPS 2020 | arXiv 2009.01325 | kl penalised ppo on text || V |

## d old proposal references fixed

| # | authors | title | venue year | id | st |
|---|---|---|---|---|---|
| 1 | Haikang Deng, Colin Raffel | Reward-Augmented Decoding: Efficient Controlled Text Generation With a Unidirectional Reward Model | EMNLP 2023 | arXiv 2310.09520 / 10.18653/v1/2023.emnlp-main.721 | V |
| 2 | Ashutosh Baheti, Ximing Lu, Faeze Brahman, Ronan Le Bras, Maarten Sap, Mark Riedl | Leftover Lunch: Advantage-based Offline Reinforcement Learning for Language Models (A-LoL) | ICLR 2024 | arXiv 2305.14718 | V |
| 3 | Daphne Ippolito, Daniel Duckworth, Chris Callison-Burch, Douglas Eck | Automatic Detection of Generated Text is Easiest when Humans are Fooled | ACL 2020 | arXiv 1911.00650 / 10.18653/v1/2020.acl-main.164 || V |
| 4 | Kevin Yang, Dan Klein | FUDGE: Controlled Text Generation With Future Discriminators | NAACL 2021 | arXiv 2104.05218 || V |
| 5 | Wendi Li, Wei Wei, Kaihe Xu, Wenfeng Xie, Dangyang Chen, Yu Cheng | Reinforcement Learning with Token-level Feedback for Controllable Text Generation (TOLE) | Findings of NAACL 2024 | arXiv 2403.11558 / aclanthology 2024.findings-naacl.111 | V |

## wrong citations in the old proposal
- "Ouyang et al. Fine-Tuning LMs from Human Preferences 2023" mixes two papers. Fine-Tuning LMs from Human Preferences is Ziegler et al. 2019 arXiv 1909.08593. Ouyang et al. is InstructGPT NeurIPS 2022 arXiv 2203.02155. Neither is 2023
- A-LoL first author is Baheti, with five coauthors. The early arXiv title was Improving Language Models with Advantage-based Offline Policy Gradients. Cite the ICLR 2024 version
- RAD is Haikang Deng and Colin Raffel EMNLP 2023 only
- "M. Kim, H. Lee, K. M. Yoo, J. Park, Reinforcement Learning with Token-level Feedback for Controllable Text Generation, ArXiv 2023" has entirely wrong authors and year. real paper is Wendi Li et al. arXiv 2403.11558 Findings of NAACL 2024
