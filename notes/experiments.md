# Experiment log

## 2026-12-21: E0 smoke detector (M2, MPS)
- Config: `configs/smoke.yaml`, DistilBERT, 200 train / 50 val / 100 test, 1 epoch, batch size 4, `DET_MAX_LEN=256`
- Runtime: about 42 s total, 22 s of it training
- Result: AUROC 0.892, TPR@1%FPR 0.70, eval loss 0.555
- Note: with only 100 test texts, TPR@1%FPR is very noisy. Treat this as a check that the pipeline runs, not as a result.
- Fixes needed to get here:
  - Pinned `datasets<3.2` and `pyarrow<17` to work with `numpy<2`.
  - Batch size 16 at length 512 ran out of memory on MPS.
