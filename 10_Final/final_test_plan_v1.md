# Plan for the final test, version 1

Date: 2027-01-02. Written after the development stage. No model has been run on the 207 locked test images (130 Healthy, 77 LSD).

- **Models.** The saved models of the development stage are used as they are: 15 files for each of the eight image models and 15 for the nodule model of E2.
  Nothing is trained again. E1 is EfficientNet-B0. E3 is `rules_v1.md`. The fingerprint of every file is in `final_freeze_v1.json`.
- **Pictures.** The test images are prepared exactly like the development images (long side 224, grey border).
- **Result of a model.** Every file sees every test image once; the reported value is the mean of the 15 files. Their scores are not combined (gate G3).
- **Thresholds.** One per model, from development data, in `final_freeze_v1.json`. The second step of E2 is fitted on the same development images as before.
- **Referral.** E1 refers an image when its entropy is above 0.296, the value that refers 20% of the development images. The share that is really referred and the
  error before and after are reported. E3 refers by its own rules.
- **Measures.** Balanced accuracy (primary), the same for images of equal size, LSD sensitivity and specificity with Wilson intervals, AUROC, PR-AUC, macro-F1, Brier score and NLL;
  E2 minus E1 and E3 minus E2; 95% intervals from 2,000 samples of whole groups.
- **Nodule answers.** The veterinarian's answers for the 44 marked test images are opened in the same run, only to compare them with the nodule model.
- **Meaning.** The test is an independent check. It decides no hypothesis and has no pass mark. The result is reported whatever it is, and nothing is changed after it.
- **Not on test images.** Size-only, cattle-only and background-only models, bad photos, explanations, correction and the five-model ensemble stay development analyses.
- **If the run stops.** A technical error may be fixed only when no result has been shown; this is written in `DECISION_LOG.md`.
