# Colab cell: (1) split-leakage check, (2) held-out test evaluation with confusion matrices.
# Run after re-creating /content/merged (old Cells 1-3). CPU runtime is fine.
import hashlib, re
from pathlib import Path
from collections import defaultdict

M = Path("/content/merged/images")
seen = defaultdict(set)
for split in ["train", "val", "test"]:
    for p in (M/split).glob("*"):
        seen[hashlib.md5(p.read_bytes()).hexdigest()].add(split)
cross = [h for h, s in seen.items() if len(s) > 1]
print("Images per split:", {s: len(list((M/s).glob('*'))) for s in ['train','val','test']})
print("Identical images found in more than one split:", len(cross))

# tank coverage per split (class 10)
L = Path("/content/merged/labels")
for split in ["train", "val", "test"]:
    n = sum(1 for f in (L/split).glob("*.txt") if any(l.startswith("10 ") for l in f.read_text().splitlines()))
    print(f"{split}: images containing tank = {n}")

from google.colab import drive; drive.mount('/content/drive')
from ultralytics import YOLO
m = YOLO("/content/drive/MyDrive/runs/aerial/weights/best.pt")
r = m.val(data="/content/merged/data.yaml", split="test", device="cpu", batch=8, plots=True,
          max_det=1000, project="/content/drive/MyDrive/runs", name="test_eval", exist_ok=True)
print("Saved: confusion_matrix.png, confusion_matrix_normalized.png, PR_curve.png in runs/test_eval/")
