# PROTOCOL — analysis plan (v1, frozen)

Status: **v1 frozen on 2026-12-28**. The supervisor approved draft v0.2 on 2026-12-23; sections 1 to 11 are that text, unchanged
(copy: `PROTOCOL_v0.2.md`). Later changes are listed in section 12 and in `DECISION_LOG.md`.

## 1. What was already known when this version was written

- Eight image models had been trained on the development folds (balanced accuracy 0.898 to 0.920). The size and background checks were
  also done: 0.848 on average within the same image size, and 0.823 for DenseNet121 trained on the background alone.
- The veterinarian had checked 185 images for visible LSD signs.
- No concept label, concept model (E2) or rule result (E3) existed. No model had been run on the locked test images. They had been
  viewed before any training, only to find photos of the same animal (D19).

The rules for E2 and E3 below were therefore written before any E2 or E3 result. The baseline results are descriptive.

## 2. Data and splits

- Source: the Devang Kaggle dataset only (D01). Study set: **1,030 images, 650 Healthy and 380 LSD**.
- V1026 is excluded: its file name says foot-and-mouth disease, which is outside this study (D06), and the veterinarian could not
  confirm LSD. It is the only file name in the set that mentions this disease.
- The folder label is the reference label and is never changed.
- The veterinarian saw no visible LSD signs in 16 of the 93 LSD images checked. These 16 **stay in the primary analysis**: missing signs
  in a photo do not show that the animal is healthy, and 288 LSD images were not checked at all. Every main result is also reported
  without them.
- Photos of the same animal or scene, and near copies, share a `group_id` and always stay in the same part.
- Locked test: 207 images (130 Healthy, 77 LSD). Development: 823 images, 5 folds repeated with seeds 0, 1 and 2, with about 15% of each
  training part held out for early stopping and thresholds. File: `03_Splits/split_manifest_v3.csv`.
- Input: long side 224 px, nothing cropped or stretched, grey padding.

## 3. Models

| Name | What it does |
| --- | --- |
| E0 | Sees only image size and file data, never the picture (shortcut floor) |
| E1 | Image model: picture to LSD or Healthy |
| E2 | Concept bottleneck: picture to four visible signs, then to LSD or Healthy from those signs only |
| E3 | E2 with fuzzy IF–THEN rules checked by the veterinarian |

- Main image model: the highest mean balanced accuracy of the eight baselines on development data; if others are within 0.01 of it, the
  one with the fewest parameters. E1 and E2 use the same image model and the same training settings.
- Training settings are the same for every model: at most 30 epochs, early stopping after 7, batch 32, AdamW, learning rate 1e-4,
  weight decay 0.01.

## 4. Concept labels

- Four signs: raised nodules, clustered lesions, scabs or crusting, visible ulceration. Answers: present, absent, cannot tell.
- **Rater 1 is the veterinarian, a co-author.** The veterinarian corrects the written definitions first, then labels 250 to 300 images:
  the 185 checked earlier (some of them test images) and about 100 more from development. These answers are the reference.
- **Rater 2 is the first author**, who is not a veterinarian. Rater 2 labels at least 100 of the same images with the same definitions,
  only for what is visible, without seeing the veterinarian's answers. These answers are used only to measure agreement.
- The veterinarian labels 50 images again after at least two weeks, without seeing the first answers.
- Images are renamed and shuffled. Folder labels and model results are not shown to the raters. The first author has worked with the
  dataset before, so rater 2 is not fully blind; the paper says so.
- Concept labels of test images are kept closed until the final test.

## 5. Measures

- Primary: balanced accuracy. In development each run uses the threshold from its own validation part. For the locked test one threshold
  is fixed beforehand from the development out-of-fold predictions.
- Always reported next to it: **size-matched balanced accuracy**, the mean of the values within 640x640 images and within images of other
  sizes. The 300x300 images are left out there because all of them are Healthy.
- Secondary: AUROC, PR-AUC, LSD sensitivity, specificity, macro-F1, Brier score, NLL.

## 6. Hypotheses

- H1: E2 is not more than 0.03 worse than E1 in balanced accuracy (lower 95% bound of E2 − E1 above −0.03).
- H2: Correcting at most two concepts by the veterinarian raises the balanced accuracy of E2.
- H3: The nodule part of E2 looks at the marked lesions more than E1 does (energy pointing game).
- H4: When at most 20% of images are referred to a veterinarian, the error among the other images is lower than without referral.
- H5: The rules (E3) meet the criterion in section 7.
- H6: E2 depends less on shortcuts than E1: its drop from all images to size-matched images is smaller (95% interval of the difference
  above 0).

H1, H5 and H6 are judged on the development out-of-fold predictions. The locked test has only 207 images: even if E1 and E2 were equal,
it would confirm the 0.03 margin in only about 4 of 10 cases, against about 9 of 10 for development. The locked test is reported once as an
independent check, with intervals.

## 7. Gates (development data only)

| Gate | Pass condition | If it fails |
| --- | --- | --- |
| Concept labels | Kappa between the two raters at least 0.60 (AC1 if a sign is present in under 10%) and at least 30 images with the sign | Merge or drop that sign |
| G1 Calibration | Calibration error interval above 0.03, or a systematic deviation; temperature is kept only if NLL improves in at least 4 of 5 folds per seed | Report calibration only |
| G2 Uncertainty | Entropy detects errors with AUROC at least 0.70, interval above 0.5 | No referral step |
| G3 Ensemble | Five seeds together lower AURC by more than the seed-to-seed SD and raise the error AUROC by at least 0.03 | Single model |
| G4 Referral | At 15 to 20% referral the remaining error falls (interval excludes 0) and LSD sensitivity does not drop | Report the curve only |
| E3 rules | Not more than 0.02 worse than E2, and better in selective risk at 85% coverage, intervention gain or noise robustness | Report as a negative result |

A part that fails its gate is left out of the final system and still reported.

## 8. Extra analyses fixed in advance

Without the 16 images of section 2; cattle-only pictures; images where the background alone points to the wrong class.

## 9. Test-access rule

Test images are used by a model once, in `08_final_test.ipynb`, after every model, rule and threshold is frozen. Nothing changes after that
run. Every access is recorded in `DECISION_LOG.md`.

## 10. Statistics

Bootstrap with 2,000 samples of whole groups for all main intervals; paired bootstrap and exact McNemar for E1, E2 and E3; corrected
resampled t-test for the eight baselines; Wilson intervals for sensitivity and specificity; Holm correction across H1 to H6.

## 11. Limitations known in advance

One dataset; no animal IDs; no laboratory confirmation; Healthy and LSD photos differ in size and setting; one veterinarian, who is also a
co-author; the second rater is not a veterinarian.

## 12. Amendments

| No. | Date | Change | Reason |
| --- | --- | --- | --- |
| A1 | 2026-12-28 | V1021 is excluded. Study set: 1,029 images, 649 Healthy and 380 LSD; development 822. File: `03_Splits/split_manifest_v4.csv`. The locked test is the same | It is a painting, and drawings are not kept. The veterinarian noted it. The other images were looked at again as thumbnails (AI-assisted); no other painting was found |
| A2 | 2026-12-28 | The veterinarian labelled 282 images before returning written corrections of the definitions | He received the definitions with the form. His comments on them will be asked for and reported |
| A3 | 2026-12-29 | Scabs or crusting and visible ulceration are dropped. Raised nodules and clustered lesions get one second round: the veterinarian first corrects the two definitions, then rater 2 marks the 69 images not used so far. Same measure (three-answer kappa, development images) and same limit (0.60). There is no third round, the veterinarian's 282 answers are not changed, and both rounds are reported. If a sign fails again, E2 and E3 are reported as exploratory | Round 1 failed the gate: kappa 0.36, 0.42, 0.24 and 0.09 on 88 images; the two dropped signs also have fewer than 30 images. The definitions had not been corrected before round 1 (see A2) |
| A4 | 2026-12-31 | Clustered lesions is dropped, so raised nodules is the only sign. E2 gives the chances of Yes, No and Cannot tell for raised nodules and decides LSD or Healthy from these three values only. E3 uses fuzzy IF-THEN rules on these three values; referral to a veterinarian is a possible result, also when the main image model says LSD but no nodule is found. The veterinarian checks the rules before E3 is scored. As A3 says, E2 and E3 are reported as exploratory. H1 to H6 and the gates do not change | Round 2 on 56 development images: kappa 0.61 for raised nodules (passed) and 0.58 for clustered lesions (failed) |
| A5 | 2027-01-02 | The rules of E3 and their calculation are fixed in `07_NeuroSymbolic/rules_v1.md`. The result for an image without nodules is called "No visible LSD signs in the image", not Healthy | The veterinarian checked the rules; no E3 result existed |
| A6 | 2027-01-02 | Explanations. (1) Grad-CAM of E1 on all development images: share of the heat on the cattle against the share of the area, hiding the hottest 20%, and an untrained network as control. (2) On the 78 development images where the veterinarian saw nodules, with boxes drawn by the first author: share of the explanation inside the boxes (energy pointing game) for Grad-CAM, LIME and SHAP of E1 (LSD minus Healthy) and for Grad-CAM of E2 (Yes minus the mean of the other two answers). H3 is E2 minus E1, both Grad-CAM, interval above 0. All methods use the same 7 x 7 squares; LIME and SHAP use 1,000 samples with hidden squares in grey. The veterinarian checks the boxes later; if he changes any, the numbers are calculated again | The proposal names LIME and SHAP, the protocol did not; no explanation had been calculated |
| A7 | 2027-01-02 | The final test is fixed in `10_Final/final_test_plan_v1.md`: the saved development models are used without new training, one threshold per model, and the mean of the 15 files is reported | The protocol did not say how the final models are made. No test image had been used |
