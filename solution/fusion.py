"""
Cross-tile duplicate fusion.
"""

from typing import List
import math

from solution.parser import Detection


def _distance(det1: Detection, det2: Detection) -> float:
    dx = det1.keypoint_x - det2.keypoint_x
    dy = det1.keypoint_y - det2.keypoint_y
    return math.sqrt(dx * dx + dy * dy)


def fuse_duplicates(
    detections: List[Detection],
    distance_threshold: float = 10.0,
) -> List[Detection]:
    """
    Merge duplicate detections coming from overlapping tiles.
    """

    if not detections:
        return []

    detections = sorted(
        detections,
        key=lambda d: d.confidence,
        reverse=True,
    )

    fused = []
    used = [False] * len(detections)

    for i, det in enumerate(detections):

        if used[i]:
            continue

        cluster = [det]
        used[i] = True

        for j in range(i + 1, len(detections)):

            if used[j]:
                continue

            other = detections[j]

            if other.class_id != det.class_id:
                continue

            if _distance(det, other) <= distance_threshold:
                cluster.append(other)
                used[j] = True

        if len(cluster) == 1:
            fused.append(cluster[0])
            continue

        total_conf = sum(d.confidence for d in cluster)

        fused_detection = Detection(
            x=sum(d.x * d.confidence for d in cluster) / total_conf,
            y=sum(d.y * d.confidence for d in cluster) / total_conf,
            width=sum(d.width for d in cluster) / len(cluster),
            height=sum(d.height for d in cluster) / len(cluster),
            confidence=max(d.confidence for d in cluster),
            class_id=det.class_id,
            keypoint_x=sum(d.keypoint_x * d.confidence for d in cluster) / total_conf,
            keypoint_y=sum(d.keypoint_y * d.confidence for d in cluster) / total_conf,
        )

        fused.append(fused_detection)

    return fused

"""
Cross-tile duplicate fusion.
"""

from typing import List
import math

from solution.parser import Detection


def _distance(det1: Detection, det2: Detection) -> float:
    dx = det1.keypoint_x - det2.keypoint_x
    dy = det1.keypoint_y - det2.keypoint_y
    return math.sqrt(dx * dx + dy * dy)


def fuse_duplicates(
    detections: List[Detection],
    distance_threshold: float = 10.0,
) -> List[Detection]:
    """
    Merge duplicate detections coming from overlapping tiles.
    """

    if not detections:
        return []

    detections = sorted(
        detections,
        key=lambda d: d.confidence,
        reverse=True,
    )

    fused = []
    used = [False] * len(detections)

    for i, det in enumerate(detections):

        if used[i]:
            continue

        cluster = [det]
        used[i] = True

        for j in range(i + 1, len(detections)):

            if used[j]:
                continue

            other = detections[j]

            if other.class_id != det.class_id:
                continue

            if _distance(det, other) <= distance_threshold:
                cluster.append(other)
                used[j] = True

        if len(cluster) == 1:
            fused.append(cluster[0])
            continue

        total_conf = sum(d.confidence for d in cluster)

        fused_detection = Detection(
            x=sum(d.x * d.confidence for d in cluster) / total_conf,
            y=sum(d.y * d.confidence for d in cluster) / total_conf,
            width=sum(d.width for d in cluster) / len(cluster),
            height=sum(d.height for d in cluster) / len(cluster),
            confidence=max(d.confidence for d in cluster),
            class_id=det.class_id,
            keypoint_x=sum(d.keypoint_x * d.confidence for d in cluster) / total_conf,
            keypoint_y=sum(d.keypoint_y * d.confidence for d in cluster) / total_conf,
        )

        fused.append(fused_detection)

    return fused