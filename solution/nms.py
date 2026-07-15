"""
Non-Maximum Suppression (NMS).
"""

from typing import List

import numpy as np

from solution.parser import Detection
from solution.config import NMS_IOU_THRESHOLD


def compute_iou(det1: Detection, det2: Detection) -> float:
    """
    Compute Intersection over Union (IoU) between two detections.
    """

    x1_min = det1.x - det1.width / 2
    y1_min = det1.y - det1.height / 2
    x1_max = det1.x + det1.width / 2
    y1_max = det1.y + det1.height / 2

    x2_min = det2.x - det2.width / 2
    y2_min = det2.y - det2.height / 2
    x2_max = det2.x + det2.width / 2
    y2_max = det2.y + det2.height / 2

    inter_x1 = max(x1_min, x2_min)
    inter_y1 = max(y1_min, y2_min)
    inter_x2 = min(x1_max, x2_max)
    inter_y2 = min(y1_max, y2_max)

    inter_width = max(0.0, inter_x2 - inter_x1)
    inter_height = max(0.0, inter_y2 - inter_y1)

    intersection = inter_width * inter_height

    area1 = det1.width * det1.height
    area2 = det2.width * det2.height

    union = area1 + area2 - intersection

    if union <= 0:
        return 0.0

    return intersection / union


def non_maximum_suppression(
    detections: List[Detection],
    iou_threshold: float = NMS_IOU_THRESHOLD,
) -> List[Detection]:
    """
    Perform class-wise Non-Maximum Suppression.
    """

    if not detections:
        return []

    detections = sorted(
        detections,
        key=lambda d: d.confidence,
        reverse=True,
    )

    selected = []

    while detections:

        best = detections.pop(0)

        selected.append(best)

        remaining = []

        for det in detections:

            if det.class_id != best.class_id:
                remaining.append(det)
                continue

            iou = compute_iou(best, det)

            if iou < iou_threshold:
                remaining.append(det)

        detections = remaining

    return selected

"""
Non-Maximum Suppression (NMS).
"""

from typing import List

import numpy as np

from solution.parser import Detection
from solution.config import NMS_IOU_THRESHOLD


def compute_iou(det1: Detection, det2: Detection) -> float:
    """
    Compute Intersection over Union (IoU) between two detections.
    """

    x1_min = det1.x - det1.width / 2
    y1_min = det1.y - det1.height / 2
    x1_max = det1.x + det1.width / 2
    y1_max = det1.y + det1.height / 2

    x2_min = det2.x - det2.width / 2
    y2_min = det2.y - det2.height / 2
    x2_max = det2.x + det2.width / 2
    y2_max = det2.y + det2.height / 2

    inter_x1 = max(x1_min, x2_min)
    inter_y1 = max(y1_min, y2_min)
    inter_x2 = min(x1_max, x2_max)
    inter_y2 = min(y1_max, y2_max)

    inter_width = max(0.0, inter_x2 - inter_x1)
    inter_height = max(0.0, inter_y2 - inter_y1)

    intersection = inter_width * inter_height

    area1 = det1.width * det1.height
    area2 = det2.width * det2.height

    union = area1 + area2 - intersection

    if union <= 0:
        return 0.0

    return intersection / union


def non_maximum_suppression(
    detections: List[Detection],
    iou_threshold: float = NMS_IOU_THRESHOLD,
) -> List[Detection]:
    """
    Perform class-wise Non-Maximum Suppression.
    """

    if not detections:
        return []

    detections = sorted(
        detections,
        key=lambda d: d.confidence,
        reverse=True,
    )

    selected = []

    while detections:

        best = detections.pop(0)

        selected.append(best)

        remaining = []

        for det in detections:

            if det.class_id != best.class_id:
                remaining.append(det)
                continue

            iou = compute_iou(best, det)

            if iou < iou_threshold:
                remaining.append(det)

        detections = remaining

    return selected