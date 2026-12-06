from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

FOLDERS = [
    "01_Dataset",
    "02_Audit",
    "03_Splits",
    "04_Baselines",
    "05_Analysis",
    "06_Annotation",
    "07_NeuroSymbolic",
    "08_Uncertainty",
    "09_XAI",
    "10_Final",
    "11_Paper",
    "notebooks",
]

if ROOT.name.lower() != "lsd_journal":
    raise SystemExit("STOP: Incorrect project folder!")

files_to_delete = []

print("\n========== RESET PREVIEW ==========")

for name in FOLDERS:
    folder = ROOT / name

    if not folder.is_dir():
        print(f"{name}: Folder not found")
        continue

    files = [
        p for p in folder.rglob("*")
        if p.is_file() or p.is_symlink()
    ]

    files_to_delete.extend(files)

    print(f"{name}: {len(files)} files")

print("-----------------------------------")
print("Total files:", len(files_to_delete))
print("Root notebook: will be cleared")
print("All existing folders: preserved")
print(".venv and .git: protected")
print("Root research documents: protected")
print("===================================\n")

nb_path = ROOT / "notebook.ipynb"
notebook = None

if nb_path.exists():
    notebook = json.loads(
        nb_path.read_text(encoding="utf-8")
    )

confirmation = input(
    "Type DELETE to confirm: "
).strip()

if confirmation != "DELETE":
    raise SystemExit("Cancelled. No files deleted.")

deleted = 0

for file in files_to_delete:
    file.unlink()
    deleted += 1

if notebook is not None:
    notebook["cells"] = []

    nb_path.write_text(
        json.dumps(notebook, indent=2),
        encoding="utf-8"
    )

print("\n========== RESET COMPLETE ==========")
print("Deleted files:", deleted)
print("Notebook cells cleared")
print("Folder structure preserved")
print("Python environment preserved")
print("Git repository preserved")
print("====================================")
