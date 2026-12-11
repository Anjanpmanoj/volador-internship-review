# ROS 2 YOLO node with per-scenario logging.
# Usage:  SCENARIO=TC05_alt15 python3 yolo_node.py
import os, csv, time
import rclpy, cv2, numpy as np
from pathlib import Path
from rclpy.node import Node
from sensor_msgs.msg import Image
from ultralytics import YOLO

SCENARIO = os.environ.get("SCENARIO", "baseline")
MODEL = os.environ.get("MODEL", "best.pt")          # or best.onnx
CONF = float(os.environ.get("CONF", "0.25"))
OUT = Path("sim_out") / SCENARIO
OUT.mkdir(parents=True, exist_ok=True)

class YoloNode(Node):
    def __init__(self):
        super().__init__("yolo_node")
        self.model = YOLO(MODEL); self.n = 0
        self.f = open(OUT / "detections.csv", "w", newline="")
        self.log = csv.writer(self.f)
        self.log.writerow(["frame", "infer_ms", "class", "conf", "x1", "y1", "x2", "y2"])
        self.create_subscription(Image, "/overhead_cam", self.cb, 1)
        self.pub = self.create_publisher(Image, "/yolo/debug_image", 1)
        self.get_logger().info(f"scenario={SCENARIO} model={MODEL} conf={CONF}")

    def cb(self, msg):
        self.n += 1
        img = np.frombuffer(msg.data, np.uint8).reshape(msg.height, msg.width, -1)
        if msg.encoding == "rgb8":
            img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        t = time.perf_counter()
        r = self.model.predict(img, conf=CONF, verbose=False)[0]
        ms = (time.perf_counter() - t) * 1000
        if len(r.boxes) == 0:
            self.log.writerow([self.n, round(ms, 1), "", "", "", "", "", ""])
        for b in r.boxes:
            self.log.writerow([self.n, round(ms, 1), r.names[int(b.cls)], round(float(b.conf), 3),
                               *[round(v, 1) for v in b.xyxy[0].tolist()]])
        self.f.flush()
        self.get_logger().info(f"frame {self.n} ({ms:.0f} ms): " + ", ".join(
            f"{r.names[int(b.cls)]}:{float(b.conf):.2f}" for b in r.boxes))
        out = r.plot()
        if self.n % 5 == 0:
            cv2.imwrite(str(OUT / f"frame_{self.n:04d}.jpg"), out)
        m = Image(); m.header = msg.header; m.height, m.width = out.shape[:2]
        m.encoding = "bgr8"; m.step = out.shape[1] * 3; m.data = out.tobytes()
        self.pub.publish(m)

rclpy.init(); rclpy.spin(YoloNode())
