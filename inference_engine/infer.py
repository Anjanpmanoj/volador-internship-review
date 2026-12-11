from ultralytics import YOLO
from pathlib import Path
import json

model = YOLO("best.pt")
IN, OUT = Path("input"), Path("output")
OUT.mkdir(exist_ok=True)

for img in IN.glob("*"):
    if img.suffix.lower() not in [".jpg",".jpeg",".png",".bmp"]: continue
    r = model.predict(str(img), conf=0.25, verbose=False)[0]
    dets = [{"class": r.names[int(b.cls)], "conf": round(float(b.conf),3),
             "box_xyxy": [round(v,1) for v in b.xyxy[0].tolist()]} for b in r.boxes]
    print(f"{img.name}: {len(dets)} detections")
    for d in dets: print("  ", d)
    r.save(filename=str(OUT/img.name))
    (OUT/(img.stem+".json")).write_text(json.dumps(dets, indent=2))