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

| # | Date | Decision | Reason | Evidence / source | Status |
| --- | --- | --- | --- | --- | --- |
| D18 | 2026-12-22 | Primary set is 1,031 images (650 Healthy, 381 LSD): V0417 and G123-1 quarantined; V0462, V0854, V0948, V0993 and V1667 added | Vet review and rating adjudication | `phase01_freeze_v2.json` | Proposed (supervisor consent pending) |
| D19 | 2026-12-22 | Split v2 replaces split v1 (v1 is kept, not used) | 31 photo pairs show the same animal or scene, or could not be ruled out; 10 of them crossed test and development. All images, including test, were viewed before any training, only for this check. The author confirmed the 31 pairs the same day, after the file was written | `same_animal_links_v1.csv`, `split_freeze_v2.json` | Decided |
| D20 | 2026-12-22 | V1026 keeps its LSD label and stays in development; it will be left out in a sensitivity analysis | The file name mentions FMD; the vet marked the LSD signs as uncertain (muddy animal) | Vet review, S185 | Proposed |
| D21 | 2026-12-22 | Answers D17: every image is resized to a 224 px long side with grey padding | Size and file data alone gave 0.831 balanced accuracy; shape and sharpness after resizing give 0.604 | `e0_metadata_summary_v1.json`, `e0_after_resize_v1.json` | Decided |
| D22 | 2026-12-22 | One setting for all eight models: at most 30 epochs, early stopping after 7, batch 32, AdamW, learning rate 1e-4, weight decay 0.01 | Fair comparison; fixed before the 15-run training | `EXPERIMENT_LOG.csv` | Decided |
| D23 | 2026-12-23 | Baseline result: no model is called the best | Means from 0.898 to 0.920; no difference stays significant after Holm correction | `baseline_comparison_v1.csv` | Decided |
| D24 | 2026-12-23 | Size-matched balanced accuracy is reported next to the overall value for every model | All 300x300 images are Healthy; the mean of the eight models falls from 0.910 to 0.848 | `baseline_size_matched_v1.csv` | Proposed |
| D25 | 2026-12-23 | DenseNet121 is the main image model (ConvNeXt-Tiny was suggested first) | Highest size-matched value (0.864; ConvNeXt-Tiny 0.835). Changed after seeing development results; the gaps are small and not proven; test images were not used | `baseline_size_matched_v1.csv` | Decided |
| D26 | 2026-12-23 | Full pictures stay the input; cattle-only pictures are an extra check | Rule fixed before the comparison. Size-matched 0.864 (full) and 0.855 (cattle only); the background alone gives 0.823 | `background_test_v1.csv` | Decided |
| D27 | 2026-12-23 | No temperature scaling for DenseNet121 (gate G1) | Calibration error 0.023 (0.017 to 0.038); temperature improved only 2 to 3 of 5 folds per seed | `calibration_densenet121_v1.csv`, notebook output | Decided |
| D28 | 2026-12-23 | How to treat the 16 LSD images where the vet saw no LSD signs | PROTOCOL.md says quarantine; the other option is to keep them and add a sensitivity analysis | `phase01_vet_review_results_v1.csv` | Pending (supervisor) |
| D29 | 2026-12-23 | V1026 is excluded; the study set is 1,030 images (replaces D20 and the image count in D18) | File name says foot-and-mouth disease, which is outside the study (D06); vet could not confirm LSD | `PROTOCOL.md` section 2 | Author decided (supervisor approval pending) |
| D30 | 2026-12-23 | The 16 LSD images without visible signs stay in the primary analysis; every main result is also shown without them (answers D28) | Missing signs do not prove a healthy animal; 288 LSD images were never checked | `PROTOCOL.md` section 2 | Author decided (supervisor approval pending) |
| D31 | 2026-12-23 | The main image model follows the rule written before the baselines: highest mean, or the smallest model within 0.01 (replaces D25) | D25 had chosen DenseNet121 after the results; by this rule the results on split v2 give EfficientNet-B0 | `PROTOCOL.md` section 3 | Author decided (supervisor approval pending) |
| D32 | 2026-12-23 | One veterinarian (co-author) and the first author label the concepts | No second veterinarian is available; stated as a limitation | `PROTOCOL.md` section 4 | Author decided (supervisor approval pending) |
| D33 | 2026-12-23 | H1, H5 and H6 are judged on development data; the locked test is one independent check; H6 (shortcut dependence) is new | 207 test images are too few for the 0.03 margin | `PROTOCOL.md` section 6 | Author decided (supervisor approval pending) |
| D34 | 2026-12-23 | Main image model: efficientnet_b0 (split v3) | Rule D31: best mean 0.918 (convnext_tiny); within 0.01: convnext_tiny, densenet121, efficientnet_b0; efficientnet_b0 is the smallest | `baseline_table_v2.csv` | Decided by the pre-set rule |
| D35 | 2026-12-23 | Gate G1 for efficientnet_b0: temperature scaling not kept | Calibration error 0.026 (0.018 to 0.041); folds improved per seed [5, 3, 1] | `main_model_checks_v2.json` | Decided by the pre-set rule |
| D36 | 2026-12-23 | Gate G2 for efficientnet_b0: passed, a referral step will be tested | Entropy finds errors with AUROC 0.902 (0.872 to 0.931) | `main_model_checks_v2.json` | Decided by the pre-set rule |
| D37 | 2026-12-28 | Protocol v1 is frozen (covers D28 to D33) | The supervisor approved draft v0.2 on 2026-12-23 | `PROTOCOL.md` | Approved by the supervisor |
| D38 | 2026-12-28 | V1021 is excluded; the study set is 1,029 images (replaces the count in D29) | It is a painting, and drawings are not kept; found through the veterinarian's note | `split_freeze_v4.json` | Existing exclusion rule applied |
| D39 | 2026-12-28 | The veterinarian's answers for 282 images are the reference concept labels | He states that he gave all answers himself; a language tool helped with the wording of some comments. 7 rows and the definitions are still to be confirmed | `concept_sample_v1.json` | Author decided |
| D40 | 2026-12-28 | Test access note: summary counts of the concept answers that included 44 test images were seen once | A check of the returned form; no model was involved. From now on only development images until the final test | `PROTOCOL.md` section 9 | Recorded |
| D41 | 2026-12-28 | Main image model: efficientnet_b0 (split v4) | Rule D31: best mean 0.925 (efficientnet_b0); within 0.01: efficientnet_b0, densenet121; efficientnet_b0 is the smallest | `baseline_table_v3.csv` | Decided by the pre-set rule |
| D42 | 2026-12-28 | Gate G1 on split v4 for efficientnet_b0: temperature scaling not kept | Calibration error 0.023 (0.017 to 0.037); folds improved per seed [4, 3, 2] | `main_model_checks_v3.json` | Decided by the pre-set rule |
| D43 | 2026-12-28 | Gate G2 on split v4 for efficientnet_b0: passed, a referral step will be tested | Entropy finds errors with AUROC 0.892 (0.862 to 0.922) | `main_model_checks_v3.json` | Decided by the pre-set rule |
| D44 | 2026-12-29 | Concept label gate, round 1: all four signs failed; scabs and ulceration are dropped | Kappa 0.36, 0.42, 0.24, 0.09 (limit 0.60); 22 and 4 images with the sign (limit 30) | `rater_agreement_v1.json` | Decided by the pre-set rule |
| D45 | 2026-12-29 | One second round for raised nodules and clustered lesions, after the definitions are corrected | Plan written before round 2; no third round | `PROTOCOL.md` A3 | Author decided (supervisor informed) |
| D46 | 2026-12-29 | Gate G3: not passed, the single model stays | Five models together: AURC 0.0159 to 0.0113 (enough), error AUROC 0.897 to 0.913 (at least 0.030 more was needed); the rule asks for both | `ensemble_v1.csv` | Decided by the pre-set rule |
| D47 | 2026-12-29 | Gate G4: passed, uncertain images are referred to a veterinarian | At 20% referral the error falls from 0.076 to 0.020 (95% interval of the change -0.069 to -0.044); LSD sensitivity 0.927 to 0.975 | `referral_v1.csv` | Decided by the pre-set rule |
| D48 | 2026-12-31 | Definitions v2 for raised nodules and clustered lesions | Yes, No and Cannot tell confirmed; a cluster is at least 3 nodules; close spots that are not clearly raised are Cannot tell | `definitions_v2.md` | Decided by the veterinarian |
| D49 | 2026-12-31 | Round 2 marking file | The first returned file came out of a software tool and no hand-saved original was found, so it was not used and no agreement was calculated from it. Rater 2 marked the 69 images again by hand after definitions v2; 5 images that did not follow the rule were checked again before the comparison | private marking file | Author decided |
| D50 | 2026-12-31 | Concept label gate, round 2: Raised nodules passed; Clustered lesions failed | Kappa 0.61 (0.44 to 0.77), 0.58 (0.42 to 0.75) on 56 development images (limit 0.60) | `rater_agreement_v2.json` | Decided by the pre-set rule |
| D51 | 2026-12-31 | Plan for one sign: E2 with three answers for raised nodules, E3 with referral; clustered lesions is dropped | Written before E2 and E3 exist; both are exploratory | `PROTOCOL.md` A4 | Author decided (supervisor to be informed) |
