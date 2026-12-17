<div align="center">

# 🐄 LSD Neuro-Symbolic Screening

**Explainable · Uncertainty-aware · Neuro-symbolic**

*Lumpy Skin Disease (LSD) screening in cattle images using veterinary-guided lesion concepts*

<br>

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![GPU](https://img.shields.io/badge/GPU-RTX%203050%206GB-76B900?style=for-the-badge&logo=nvidia&logoColor=white)
![Status](https://img.shields.io/badge/Status-Phase%2001%20Data%20Audit-F2C94C?style=for-the-badge)

</div>

---

## 📌 Overview

| | |
|---|---|
| 🎯 **Task** | Binary screening of cattle images: **Healthy** vs **LSD** |
| 🧠 **Approach** | Deep learning baselines → veterinary lesion concepts → neuro-symbolic model → uncertainty → explanations |
| 🏁 **Goal** | Accurate screening that says when it is unsure and explains its decisions in terms a veterinarian can check |

---

## 🔄 Research Pipeline

<div align="center">

**🔍 Data Audit** ➜ **✂️ Splits** ➜ **📊 Baselines** ➜ **🩺 Lesion Concepts** ➜ **🧩 Neuro-Symbolic Model** ➜ **🎲 Uncertainty** ➜ **💡 XAI** ➜ **📝 Paper**

</div>

---

## 🗂️ Dataset

| | |
|---|---|
| 📦 **Source** | Kaggle *Cattle Diseases* dataset (Devang) |
| 🏷️ **Classes** | Healthy, LSD (FMD class excluded) |
| 📄 **Details** | [`DATASET_CARD.md`](DATASET_CARD.md) |

> [!NOTE]
> Raw images are **not** stored in this repository. Download the dataset and place the images like this:

```
lsd_journal/
├── healthy/
└── lumpy/
```

### 📊 Phase 01 Audit Snapshot

| Stage | Images |
|:---|---:|
| Initial manifest | **2,498** |
| Provisional set | **2,109** |
| Reconciled dataset | **2,103** |
| Screening set | **1,983** |

<sub>Numbers may change while the audit is still running.</sub>

<details>
<summary><b>🔍 What the audit does (click to open)</b></summary>

<br>

1. **Hashing:** file SHA-256, pixel SHA-256 and perceptual hash for every image, to find exact and near duplicates
2. **Photo groups:** duplicate photos share one `photo_group_id`, so one group can stay inside one split
3. **Label check:** labels are checked and each image gets an eligibility status
4. **Manual review:** quality, mosaic, pair and cross-group review, done in batches
5. **Integrity:** original images are never modified (checked in the notebook)

</details>

---

## 📁 Repository Structure

| Folder | Purpose |
|:---|:---|
| 📂 `01_Dataset/` | Dataset metadata |
| 📂 `02_Audit/` | Phase 01 data audit: manifests, review sheets, cache |
| 📂 `03_Splits/` | Train / validation / test splits |
| 📂 `04_Baselines/` | Baseline deep learning models |
| 📂 `05_Analysis/` | Result analysis |
| 📂 `06_Annotation/` | Veterinary lesion-concept annotation |
| 📂 `07_NeuroSymbolic/` | Concept-based neuro-symbolic model |
| 📂 `08_Uncertainty/` | Uncertainty estimation |
| 📂 `09_XAI/` | Explanations |
| 📂 `10_Final/` | Final model and results |
| 📂 `11_Paper/` | Paper drafts, figures and tables |
| 📂 `notebooks/` | Extra notebooks |

| File | What it holds |
|:---|:---|
| 📓 `notebook.ipynb` | Main research notebook (run cell by cell) |
| 📋 `PROJECT_BRIEF.md` | Research question and aims |
| 🧪 `PROTOCOL.md` | Study protocol |
| 🗃️ `DATASET_CARD.md` | Dataset source, classes and known issues |
| ✍️ `DECISION_LOG.md` | Every data and method decision |
| 📈 `EXPERIMENT_LOG` | Experiment runs and results |
| 🔁 `reset_project.py` | Project reset utility (read it before running) |

---

## ⚙️ Setup (Windows + VS Code)

**1. Clone the repository**

```powershell
git clone https://github.com/therash08/lsd-neuro-symbolic-screening.git
cd lsd-neuro-symbolic-screening
```

**2. Create the environment**

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**3. Turn on notebook output stripping**

```powershell
nbstripout --install --attributes .gitattributes
```

**4. Run**

- Open the folder in VS