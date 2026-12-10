"""Day 24 guideline-v0 flags, compatible with script_eval.py and bev_viz.py.

Flags request inspection; they never edit annotations. Inputs are only the given
snapshot and its LiDAR. No audit, later snapshot or gold is used by any rule.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.checks_starter import Context as StarterContext, load_points, load_snapshot
from scripts.prelabel import area, clip, corners

RULE_INFO = {
    "R_DAY": ("R-T045-04", "E2", "Đáy lệch nền ước lượng >0.30 m; cần kiểm Side."),
    "R_SIZE": ("Bảng 4.3/E3", "E3", "Một chiều ngoài khoảng lớp với dung sai ±15%."),
    "R_PTS": ("R-T045-02", "E6", "Ít hơn 5 điểm trong hộp; kiểm camera trước khi kết luận hộp ma."),
    "R_CLASS_CAR_TRUCK": ("R-T045-05", "E4", "Car dài >5.3 m hoặc cao >2.1 m; đối chiếu lớp/kích thước."),
    "R_DUPLICATE": ("E6; ví dụ T4", "E6", "Hai hộp cùng lớp có BEV-IoU >0.30 và chồng cao ≥50%; gắn cờ hộp yếu hơn."),
    "R_AXIS": ("R-T045-03", "E1", "Trục điểm PCA lệch yaw >30°; không phân biệt đầu/đuôi 180°."),
}
EPS = 1e-9


class Context(StarterContext):
    """Reuse the lab's geometry and cache repeated per-box computations."""

    def __init__(self, points, boxes):
        if points.ndim != 2 or points.shape[1] < 3 or not np.isfinite(points[:, :3]).all():
            raise ValueError("LiDAR phải là mảng điểm hữu hạn N×3/N×4")
        super().__init__(points, boxes)
        self._inside, self._ground, self._pairs = {}, {}, {}

    def points_in_box(self, box):
        key = box["id"]
        if key not in self._inside:
            self._inside[key] = super().points_in_box(box)
        return self._inside[key]

    def ground_z(self, box):
        key = box["id"]
        if key not in self._ground:
            self._ground[key] = super().ground_z(box)
        return self._ground[key]

    def local_object_xy(self, box):
        points = self.points_in_box(box)
        # Exclude the bottom band, which may contain the road or wheel contacts.
        low = box["z"] - box["h"] / 2 + 0.15 * box["h"]
        return points[points[:, 2] > low, :2]

    def bev_iou(self, first, second):
        key = tuple(sorted((first["id"], second["id"])))
        if key not in self._pairs:
            distance = math.hypot(first["x"]-second["x"], first["y"]-second["y"])
            radius = (math.hypot(first["l"], first["w"]) + math.hypot(second["l"], second["w"])) / 2
            overlap = area(clip(corners(first), corners(second))) if distance < radius else 0.0
            union = first["l"] * first["w"] + second["l"] * second["w"] - overlap
            self._pairs[key] = min(1.0, max(0.0, overlap / union)) if union > 0 else 0.0
        return self._pairs[key]


def rule_day(box, ctx):
    """Original starter ground heuristic; ground is not a gold surface."""
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom-ground) > 0.30 + EPS else []


def rule_size(box, ctx):
    return ["E3"] if any(not low-EPS <= box[axis] <= high+EPS
                         for axis, (low, high) in zip(("l", "w", "h"), ctx.size_range(box["cls"]))) else []


def rule_pts(box, ctx):
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_class_car_truck(box, ctx):
    # The explicit OR condition in v0; width alone is not a Car/Truck criterion.
    return ["E4"] if box["cls"] == "Car" and (box["l"] > 5.3+EPS or box["h"] > 2.1+EPS) else []


def _support_rank(box, ctx):
    # Tie breaking is deterministic, not a learned mapping of dataset IDs.
    return (len(ctx.points_in_box(box)), box["l"]*box["w"]*box["h"], -int(box["id"]) if box["id"].isdigit() else 0, box["id"])


def rule_duplicate(box, ctx):
    for other in ctx.boxes:
        if other["id"] == box["id"] or other["cls"] != box["cls"]:
            continue
        vertical = max(0.0, min(box["z"]+box["h"]/2, other["z"]+other["h"]/2)
                       - max(box["z"]-box["h"]/2, other["z"]-other["h"]/2))
        if vertical < 0.5 * min(box["h"], other["h"]):
            continue
        if ctx.bev_iou(box, other) > 0.30+EPS and _support_rank(box, ctx) < _support_rank(other, ctx):
            return ["E6"]
    return []


def rule_axis(box, ctx):
    if box["cls"] == "Pedestrian":
        return []
    xy = ctx.local_object_xy(box)
    if len(xy) < 20:
        return []
    covariance = np.cov(xy, rowvar=False)
    values, vectors = np.linalg.eigh(covariance)
    if values[-1] <= EPS or values[-1] < 4.0 * max(values[0], EPS):
        return []  # An almost round/square cluster has no reliable long axis.
    major = vectors[:, -1]
    heading = np.array([math.cos(box["yaw"]), math.sin(box["yaw"])])
    # abs(dot) removes PCA's arbitrary sign; a 180-degree reversal stays invisible.
    angle = math.acos(float(np.clip(abs(np.dot(major, heading)), 0, 1)))
    return ["E1"] if angle > math.radians(30)+EPS else []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    try:
        grouped = load_snapshot(args.snapshot)
        flags = []
        rules = [(f"R_{name[5:].upper()}", func) for name, func in globals().items()
                 if name.startswith("rule_") and callable(func)]
        for frame, boxes in grouped.items():
            ctx = Context(load_points(args.data_vf, frame), boxes)
            for box in boxes:
                for name, func in rules:
                    flags.extend((frame, box["id"], code, name) for code in func(box, ctx))
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle); writer.writerow(("frame", "box_id", "ma_loi", "luat")); writer.writerows(flags)
        else:
            writer = csv.writer(sys.stdout); writer.writerow(("frame", "box_id", "ma_loi", "luat")); writer.writerows(flags)
        print(json.dumps(dict(cuboid=sum(map(len, grouped.values())), co=len(flags), so_luat=len(rules)), ensure_ascii=False), file=sys.stderr)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()
