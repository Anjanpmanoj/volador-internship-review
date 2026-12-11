# Check that best.onnx gives the same detections as best.pt on the same images.
# Usage: pip install onnxruntime ; python onnx_parity.py input/
import sys
from pathlib import Path
from ultralytics import YOLO

pt, ox = YOLO("best.pt"), YOLO("best.onnx")

def iou(a, b):
    x1, y1, x2, y2 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    i = max(0, x2 - x1) * max(0, y2 - y1)
    return i / ((a[2]-a[0])*(a[3]-a[1]) + (b[2]-b[0])*(b[3]-b[1]) - i + 1e-9)

for img in sorted(Path(sys.argv[1] if len(sys.argv) > 1 else "input").glob("*")):
    if img.suffix.lower() not in [".jpg", ".jpeg", ".png", ".bmp"]:
        continue
    a = pt.predict(str(img), conf=0.25, verbose=False)[0].boxes
    b = ox.predict(str(img), conf=0.25, imgsz=640, verbose=False)[0].boxes
    A = [(int(c), x.tolist()) for c, x in zip(a.cls, a.xyxy)]
    B = [(int(c), x.tolist()) for c, x in zip(b.cls, b.xyxy)]
    matched = sum(1 for ca, xa in A if any(ca == cb and iou(xa, xb) > 0.9 for cb, xb in B))
    ok = len(A) == len(B) and matched == len(A)
    print(f"{img.name}: pt={len(A)} onnx={len(B)} matched(IoU>0.9)={matched} -> {'PASS' if ok else 'CHECK'}")
