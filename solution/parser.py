"""
ONNX output parser.
"""

from dataclasses import dataclass
from typing import List

import numpy as np

from solution.config import CONFIDENCE_THRESHOLD


@dataclass
class Detection:

    x:float
    y:float
    width:float
    height:float

    confidence:float
    class_id:int

    keypoint_x:float
    keypoint_y:float


def parse_predictions(
    output,
    confidence_threshold=CONFIDENCE_THRESHOLD
)->List[Detection]:

    predictions=output.squeeze(0).T

    detections=[]

    for p in predictions:

        cls_scores=p[4:7]

        class_id=int(np.argmax(cls_scores))

        confidence=float(cls_scores[class_id])

        if confidence<confidence_threshold:
            continue

        detections.append(

            Detection(

                x=float(p[0]),
                y=float(p[1]),
                width=float(p[2]),
                height=float(p[3]),

                confidence=confidence,
                class_id=class_id,

                keypoint_x=float(p[7]),
                keypoint_y=float(p[8]),

            )

        )

    return detections

"""
ONNX output parser.
"""

from dataclasses import dataclass
from typing import List

import numpy as np

from solution.config import CONFIDENCE_THRESHOLD


@dataclass
class Detection:

    x:float
    y:float
    width:float
    height:float

    confidence:float
    class_id:int

    keypoint_x:float
    keypoint_y:float


def parse_predictions(
    output,
    confidence_threshold=CONFIDENCE_THRESHOLD
)->List[Detection]:

    predictions=output.squeeze(0).T

    detections=[]

    for p in predictions:

        cls_scores=p[4:7]

        class_id=int(np.argmax(cls_scores))

        confidence=float(cls_scores[class_id])

        if confidence<confidence_threshold:
            continue

        detections.append(

            Detection(

                x=float(p[0]),
                y=float(p[1]),
                width=float(p[2]),
                height=float(p[3]),

                confidence=confidence,
                class_id=class_id,

                keypoint_x=float(p[7]),
                keypoint_y=float(p[8]),

            )

        )

    return detections