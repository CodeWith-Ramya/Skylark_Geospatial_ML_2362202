"""
Detection filtering utilities.
"""

from typing import List

from solution.parser import Detection


def confidence_filter(
    detections: List[Detection],
    threshold: float,
) -> List[Detection]:
    """
    Filter detections using confidence threshold.
    """

    return [
        detection
        for detection in detections
        if detection.confidence >= threshold
    ]

"""
Detection filtering utilities.
"""

from typing import List

from solution.parser import Detection


def confidence_filter(
    detections: List[Detection],
    threshold: float,
) -> List[Detection]:
    """
    Filter detections using confidence threshold.
    """

    return [
        detection
        for detection in detections
        if detection.confidence >= threshold
    ]