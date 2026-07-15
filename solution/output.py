"""
Generate predictions.json matching the Skylark schema.
"""

import json
from pathlib import Path
from typing import List

from solution.parser import Detection


def create_detection(
    detection: Detection,
    latitude: float,
    longitude: float,
) -> dict:

    return {
        "pixel_x": float(detection.keypoint_x),
        "pixel_y": float(detection.keypoint_y),
        "longitude": float(longitude),
        "latitude": float(latitude),
        "confidence": float(detection.confidence),
    }


def create_scene(
    scene_id: str,
    detections: List[dict],
) -> dict:

    return {
        "scene_id": scene_id,
        "detections": detections,
    }


def write_predictions(
    scenes: List[dict],
    output_path: Path,
):

    output = {
        "schema_version": "1.0",
        "scenes": scenes,
    }

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            output,
            f,
            indent=2,
        )

"""
Generate predictions.json matching the Skylark schema.
"""

import json
from pathlib import Path
from typing import List

from solution.parser import Detection


def create_detection(
    detection: Detection,
    latitude: float,
    longitude: float,
) -> dict:

    return {
        "pixel_x": float(detection.keypoint_x),
        "pixel_y": float(detection.keypoint_y),
        "longitude": float(longitude),
        "latitude": float(latitude),
        "confidence": float(detection.confidence),
    }


def create_scene(
    scene_id: str,
    detections: List[dict],
) -> dict:

    return {
        "scene_id": scene_id,
        "detections": detections,
    }


def write_predictions(
    scenes: List[dict],
    output_path: Path,
):

    output = {
        "schema_version": "1.0",
        "scenes": scenes,
    }

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            output,
            f,
            indent=2,
        )