# DECISION LOG

Newest entries at the bottom. Never edit an old entry; add a new one that replaces it and say which one.
Status: **Decided** (agreed by you/supervisor), **Proposed** (suggested, not yet agreed), **Replaced**.

| # | Date | Decision | Reason | Evidence / source | Status |
| --- | --- | --- | --- | --- | --- |
| D01 | 2026-12-05 | Use only the Devang Kaggle dataset | Earlier 11,002-image audit found exact file overlap between Mendeley and Zenodo LSD datasets; avoid misleading "independent" validation | Own audit | Decided |
| D02 | 2026-12-05 | Binary task: Healthy vs LSD | Focus of the proposal | Proposal | Decided |
| D03 | 2026-12-05 | Calibration, ensembles and temperature scaling are candidates, not fixed components | Supervisor feedback point 2 | Supervisor feedback | Decided |
| D04 | 2026-12-05 | Fuzzy rules need an operational definition, elicitation and validation plan | Supervisor feedback point 1 | Supervisor feedback; review Section F | Decided |
| D05 | 2026-12-05 | Review verdict: GO WITH REQUIRED CHANGES | Data audit can start; neuro-symbolic phase waits for fixes | Methodological review doc | Decided |
| D06 | 2026-12-06 | FMD excluded from all experiments | Simplify to the binary task | Your decision | Decided |
| D07 | 2026-12-06 | FMD folder is still scanned once (Phase 1 Step 4) for exact copies of Healthy/LSD files; it is never trained or tested on | A copy across folders signals a label problem; costs seconds | Review Section D | Proposed |
| D08 | 2026-12-06 | Code in VS Code Jupyter notebooks, one notebook per phase, local GPU | Your preference | — | Decided |
| D09 | 2026-12-06 | Merge the blinded label screen and the rapid lesion check into one veterinary pass (`vet_sheet.csv`: lsd_compatible, any_skin_lesion) | Saves ~2 hours of veterinary time | Plan discussion | Proposed |
| D10 | 2026-12-06 | Lesion boxes drawn on LSD test images only (~76) by default; development boxes only if time allows | Saves ~2.5 hours; XAI settings use library defaults | Plan discussion | Proposed |
| D11 | — | Near-duplicate thresholds HASH_MAX_DIST and EMB_MIN_COS | Set after looking at the Step 6–7 histograms | `phase1_summary.md` | Pending |

| D16 | 2026-12-06 | Raw_Images copy skipped; 01_Dataset/Extracted/healthy and /lumpy are the read-only raw images | Avoid two copies of the same files | Phase 01 | Decided |
| D17 | 2026-12-06 | Class-dependent resolution found: Healthy median 300×300 px (14.8 KB) vs LSD 640×640 px (50.3 KB). Test with a metadata-only classifier in E0; decide on resolution harmonisation after that | Shortcut risk | Cell 7 output | Pending |