LSD Neuro-Symbolic Screening

An explainable, uncertainty-aware neuro-symbolic framework for Lumpy Skin Disease (LSD) screening in cattle images, using veterinary-guided lesion concepts.

Status: Data audit (Phase 01) in progress · Private research repository

Overview
Task: Binary screening of cattle images: Healthy vs LSD
Approach: Deep learning baselines → neuro-symbolic model built on lesion concepts defined with veterinary guidance → uncertainty estimation → explanations
Goal: A screening model that is accurate, says when it is unsure, and explains its decisions in terms a veterinarian can check
Dataset
Source: Kaggle Cattle Diseases dataset (Devang)
Classes used: Healthy and LSD (FMD class excluded)
Full details: DATASET_CARD.md

Raw images are not stored in this repository. Download the dataset and place the images like this:

lsd_journal/
├── healthy/
└── lumpy/
Phase 01 audit snapshot
Stage	Images
Initial manifest	2,498
Provisional set	2,109
Reconciled dataset	2,103
Screening set	1,983

Numbers may change while the audit is still running.

What the audit does:

Hashes every image (file SHA-256, pixel SHA-256, perceptual hash) to find exact and near duplicates
Groups duplicate photos (photo_group_id) so one photo group can stay inside one split
Checks labels and marks each image's eligibility
Manual review in batches: quality, mosaics, image pairs, cross-group reconciliation
Never modifies the original images (integrity check in the notebook)
Repository structure
├── 01_Dataset/          Dataset metadata
├── 02_Audit/            Phase 01 data audit
│   ├── manifests/       Image manifests (hashes, photo groups, labels)
│   ├── review_sheets/   Manual review decisions
│   └── cache/           Cached audit results
├── 03_Splits/           Train / validation / test splits
├── 04_Baselines/        Baseline deep learning models
├── 05_Analysis/         Result analysis
├── 06_Annotation/       Veterinary lesion-concept annotation
├── 07_NeuroSymbolic/    Concept-based neuro-symbolic model
├── 08_Uncertainty/      Uncertainty estimation
├── 09_XAI/              Explanations
├── 10_Final/            Final model and results
├── 11_Paper/            Paper drafts, figures and tables
├── notebooks/           Extra notebooks
├── notebook.ipynb       Main research notebook (run cell by cell)
├── reset_project.py     Project reset utility (read it before running)
├── PROJECT_BRIEF.md     Research question and aims
├── PROTOCOL.md          Study protocol
├── DATASET_CARD.md      Dataset source, classes and known issues
├── DECISION_LOG.md      Record of every data and method decision
└── EXPERIMENT_LOG       Experiment runs and results
Setup (Windows + VS Code)
powershell
git clone https://github.com/therash08/lsd-neuro-symbolic-screening.git
cd lsd-neuro-symbolic-screening

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# strip notebook outputs before every commit
nbstripout --install --attributes .gitattributes

Then:

Open the folder in VS Code
Select the .venv kernel (Python 3.12) for notebook.ipynb
Put the images in healthy/ and lumpy/
Run the notebook cells from top to bottom

Tested on: Python 3.12.10 · NVIDIA RTX 3050 laptop GPU (6 GB VRAM)

Notebook outputs

The notebook outputs (image grids, plots) are removed before each commit using nbstripout, because the notebook with outputs is larger than 200 MB. On GitHub you will see only the code. Run the cells to see the outputs again.

Roadmap
[ ] Data audit (in progress)
[ ] Train / validation / test splits
[ ] Baseline models
[ ] Veterinary lesion-concept annotation
[ ] Neuro-symbolic model
[ ] Uncertainty estimation
[ ] Explainability (XAI)
[ ] Final evaluation
[ ] Paper
Research rules
Original images are never modified
Every data and method decision is written in DECISION_LOG.md
Every experiment run is written in EXPERIMENT_LOG
Team
Rasidul Hoque Chowdhury (therash08): dataset and implementation
Veterinary collaborator: lesion concepts and annotation review
Supervisor: add name
License

Private research repository, not yet licensed for reuse. The dataset follows its original Kaggle license.

Citation

Will be added after publication.
