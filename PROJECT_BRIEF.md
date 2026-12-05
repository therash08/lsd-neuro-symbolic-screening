# PROJECT BRIEF — LSD screening with veterinary lesion concepts

Last updated: 2026-12-06 · Current phase: **P1 Data preparation** (notebook `01_data_preparation.ipynb`)

## Aim

Screen cattle photographs for visual signs compatible with lumpy skin disease (LSD) using a model that predicts
veterinary-defined lesion concepts first, then decides or refers the image to a veterinarian. This is screening
support, not diagnosis.

Working title: *An Explainable, Uncertainty-Aware Neuro-Symbolic Framework for Lumpy Skin Disease Screening in
Cattle Using Veterinary-Guided Lesion Concepts.* Fallback title if the rule layer fails its test: *Veterinary
Lesion Concepts for Explainable, Uncertainty-Aware Screening of Lumpy Skin Disease in Cattle Photographs.*

## Scope (fixed unless DECISION_LOG.md says otherwise)

- Dataset: Devang, "Cattle diseases datasets", Kaggle. Single source. No external clinical validation claimed.
- Task: binary, **Healthy vs LSD**. FMD is excluded from every experiment (decision 2026-12-06).
- Labels are folder names; a blinded veterinary screen checks them in Phase 1.
- Compute: local GPU; code in VS Code Jupyter notebooks, one notebook per phase.

## Key facts and their status

| Fact | Value | Status / source |
| --- | --- | --- |
| Raw files reported | Healthy 1,291 · LSD 1,207 · FMD 746 | From the proposal; **verify in Phase 1 Step 2** |
| Same dataset after published cleaning | Healthy 753 · LSD 380 · FMD 144 | Valerio & Ticona 2026, Vet Sci 13(9):962, Table 1 — read via a web summary tool; **check the paper's table yourself before citing** |
| Expected locked test size (20%) | ~227 images, ~76 LSD | Arithmetic on the published counts; will change with our own cleaning |
| Already published on this dataset | grouped CV, calibration, temperature scaling, thumbnail shortcut controls, Grad-CAM sanity checks | Valerio & Ticona 2026 |
| Not yet published (our target gap) | expert lesion concepts, saliency checked against expert lesion boxes, selective referral | Valerio & Ticona list the last two as limitations/future work; novelty still needs a systematic search |
| Closest competitor to read in full | Bai et al. 2026, Vet J 317:106630 | Full text not yet read |

## Phases and notebooks

| Phase | Notebook | Output | Gate / milestone |
| --- | --- | --- | --- |
| P0 Protocol & literature | — | `PROTOCOL.md` v1 | M0 supervisor approval |
| P1 Data preparation | `01_data_preparation.ipynb` | `clean_manifest.csv`, blinded vet packet | — |
| P2 Split | `02_split.ipynb` | `split_manifest.csv` (locked test + 5 folds × 3 seeds) | M1 data frozen |
| P3 Baselines | `03_baselines.ipynb` | probe table, out-of-fold predictions, E0 shortcut floor, calibration diagnostics | — |
| A1 Concept pilot | (annotation tool) | κ per concept, completeness oracle | M2 method selection |
| A2 + P5 Concepts & rules | `05_concepts_rules.ipynb` | E2–E4 on development folds | — |
| P6 Uncertainty, P7 XAI | `06_uncertainty.ipynb`, `07_xai.ipynb` | gate outcomes, frozen thresholds and settings | M3 everything frozen |
| P8 Locked test | `08_final_test.ipynb` | final tables with intervals | M4 manuscript |

## Files in this project

| File | Purpose | Update when |
| --- | --- | --- |
| `PROJECT_BRIEF.md` | This page: what the project is and where it stands | A phase ends or scope changes |
| `PROTOCOL.md` | The analysis plan fixed before results are seen | Only through a dated entry in `DECISION_LOG.md` |
| `DECISION_LOG.md` | Every decision, with date, reason and evidence | Every decision |
| `DATASET_CARD.md` | Facts about the data and the cleaning results | After each data step |
| `EXPERIMENT_LOG.csv` | One row per model run with its result | Every run |

## Rules for anyone helping, including AI assistants

1. Use facts from these files or from a cited source. If a fact is not here, say it is unknown; do not guess.
2. Mark claims as Verified, Assumption, Proposed or Unverified.
3. Never invent references, DOIs, dataset counts or results. Every number in the paper must trace to a file in
   `data/manifests/` or `outputs/`.
4. Read `DECISION_LOG.md` before suggesting a change; a newer entry overrides an older one.
5. The locked test set is not loaded, viewed or analysed before milestone M3.
