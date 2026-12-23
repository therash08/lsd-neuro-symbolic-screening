# PROTOCOL — analysis plan (DRAFT v0, not frozen)

Status: **draft for supervisor review at M0**. Once approved, write "v1 frozen on <date>" here. After that,
change it only through a dated entry in `DECISION_LOG.md`. All values below are Proposed.

## Data and splits

- Clean set from `clean_manifest.csv` after the veterinary label screen.
- Discordant folder/vet labels are quarantined from the primary analysis and used in a sensitivity analysis.
- Locked test: fold 0 of `StratifiedGroupKFold(n_splits=5)` with similarity families as groups, seed 42.
- Development: 5-fold `StratifiedGroupKFold`, repeated with seeds 0, 1, 2. Inside each training fold, a
  group-safe ~15% slice for early stopping, temperature fitting and thresholds.

## Primary metric and comparison

- Primary metric: balanced accuracy at a threshold chosen on development out-of-fold predictions.
- Secondary: AUROC, PR-AUC, LSD sensitivity, specificity, Macro-F1, Brier score, NLL.
- Primary comparison: E2 (strict concept bottleneck) vs E1 (image-only), non-inferiority margin −0.03.

## Hypotheses

- H1: E2 is non-inferior to E1 on balanced accuracy (lower 95% bound of E2 − E1 above −0.03).
- H2: Expert intervention on at most two concepts raises E2's balanced accuracy.
- H3: The nodule-concept head's saliency has a higher energy pointing game than E1's saliency.
- H4: At ≤ 20% referral, error among accepted images is lower than without referral.
- H5: The rule layer (E3) meets the criterion below.

## Gates (decided on development data only)

| Gate | Pass condition |
| --- | --- |
| Concept pilot | κ ≥ 0.60 (AC1 ≥ 0.60 if prevalence < 10%) and ≥ 30 positives in development |
| G1 Recalibrate | ECE interval above 0.03 or systematic reliability-diagram deviation; keep temperature only if held-out NLL improves in ≥ 4 of 5 folds per seed |
| G2 Uncertainty informative | Error-detection AUROC of entropy ≥ 0.70, interval above 0.5 |
| G3 Ensemble | 5-seed ensemble lowers AURC by more than seed-to-seed SD and raises error AUROC by ≥ 0.03 |
| G4 Referral useful | At ≤ 15–20% referral, accepted-case error falls (bootstrap interval excludes 0) and LSD sensitivity does not drop |
| E3 criterion | Non-inferior to E2 (≥ −0.02) and better on selective risk at 85% coverage, intervention gain or noise robustness |

## Test-access rule

Test images are loaded only by `08_final_test.ipynb`, after M3, once. No model, rule, threshold or XAI setting
changes after that run. Every test access is recorded in `DECISION_LOG.md`.

## Statistics

Wilson intervals for sensitivity and specificity; stratified bootstrap (2,000 resamples) for other test metrics;
paired bootstrap, exact McNemar and DeLong for paired comparisons; Holm correction across H1–H5.
