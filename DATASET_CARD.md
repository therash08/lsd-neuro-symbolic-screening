# DATASET CARD — Devang "Cattle diseases datasets" (Healthy vs LSD subset)

## Source

| Item | Value | Status |
| --- | --- | --- |
| Name | Cattle diseases datasets | Verified (Kaggle page) |
| URL | https://www.kaggle.com/datasets/devang03mgr/cattle-diseases-datasets | Verified |
| Uploader handle | devang03mgr | Verified |
| Description on page | "A collection of cattle images categorized by disease type." | Verified; no provenance given |
| Licence | Pending — copy it from the Kaggle page before writing the paper (needed for the data-availability statement and for showing example images) | Unknown; not blocking for Phases 02–10 |
| Kaggle version, download date | Unknown — original ZIP not in `01_Dataset/Original_Archive/` (decision pending) | — |
| ZIP SHA-256 | Not available unless the ZIP is downloaded again | — |

## How the images were made and labelled

- Origin of the photographs: **unknown** (no collection protocol published).
- Labels: folder names only. No statement of veterinary or laboratory confirmation.
- No animal, farm or date identifiers, so splits cannot be animal-independent.
- Classes used: Healthy, LSD. FMD is excluded from all experiments (DECISION_LOG D06); the FMD folder was not kept (D15).
- Image folders: `01_Dataset/Extracted/healthy` (Healthy) and `01_Dataset/Extracted/lumpy` (LSD), read-only (D16).

## Counts

| Stage | Healthy | LSD | Source |
| --- | --- | --- | --- |
| Reported raw | 1,291 | 1,207 | Proposal; matches our count |
| Our raw count | 1,291 | 1,207 | `01_Dataset/Dataset_Inventory.csv` (2026-12-06; 0 unreadable) |
| After our cleaning | TODO | TODO | `02_Audit/final_clean_manifest.csv` |
| After veterinary label screen | TODO | TODO | Phase 03 |
| Reference: Valerio & Ticona 2026 after their cleaning | 753 | 380 | Vet Sci 13(9):962, Table 1 (check the table yourself) |

## Phase 01 image profile (verified 2026-12-06)

| Property | Healthy | LSD |
| --- | --- | --- |
| Format | JPEG 1,290 · PNG 1 | JPEG 1,207 |
| Median size | 300×300 px | 640×640 px |
| Width range | 153–1,081 px | 194–640 px |
| Height range | 144–1,080 px | 145–800 px |
| Median file size | 14.8 KB | 50.3 KB |
| Distinct sizes | 183 | 74 |
| Most common sizes | 300×300 (430, 33.3%) · 640×640 (195, 15.1%) · 256×256 (107, 8.3%) · 275×183 (107, 8.3%) · 259×194 (43, 3.3%) | 640×640 (898, 74.4%) · 256×256 (63, 5.2%) · 300×168 (41, 3.4%) · 259×194 (26, 2.2%) · 275×183 (24, 2.0%) |
| Short side < 128 px | 0 | 0 |
| Exact duplicates (same pixels) | 0 groups, within and across classes | |

**Shortcut warning.** A rule "640×640 → LSD" alone gives LSD sensitivity 74.4% and specificity 84.9% (balanced accuracy ≈ 79.6%)
without looking at any lesion. Sizes such as 275×183, 259×194 and 300×168 resemble web-search thumbnails (Assumption, not verified).

## Cleaning protocol (Phase 02)
a
1. Inventory with file and pixel SHA-256.
2. Exact duplicates by pixel hash across both classes (Phase 01: none found).
3. Near duplicates: pHash + dHash over 8 flip/rotation versions, plus ResNet50 embedding cosine; every candidate
   pair reviewed by eye, except pairs at hash distance ≤ 2, which are marked the same automatically
   (`near_duplicate_candidates.csv`).
4. Content review with reason codes WM, ILL, COLL, SCR, NONC, DEG, AUG (`quality_review.csv`).
5. Groups spanning two classes are quarantined; one image is kept per duplicate group.
6. Blinded veterinary label screen (`label_review.csv`); the key linking blind IDs to images stays private.

## Audit results (Phase 02)

TODO — paste the summary printed at the end of `02_audit.ipynb` here.

## Known limitations

- Single source of unknown origin; acquisition style may differ between classes (shortcut risk).
- Duplicate and family grouping cannot detect the same animal photographed on different occasions.
- Labels are not clinically confirmed; the paper must use "LSD-compatible signs", not "diagnosis".
