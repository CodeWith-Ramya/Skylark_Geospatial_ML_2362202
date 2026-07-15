"""
Post-processing utilities.
"""

from typing import List

from rasterio.windows import Window

from solution.parser import Detection


def reverse_letterbox(
    detections: List[Detection],
    scale: float,
    pad_x: int,
    pad_y: int,
):

    for det in detections:

        det.x=(det.x-pad_x)/scale
        det.y=(det.y-pad_y)/scale

        det.width/=scale
        det.height/=scale

        det.keypoint_x=(det.keypoint_x-pad_x)/scale
        det.keypoint_y=(det.keypoint_y-pad_y)/scale

    return detections


def clip_to_tile(
    detections,
    tile_width,
    tile_height,
):

    valid=[]

    for det in detections:

        if det.keypoint_x<0:
            continue

        if det.keypoint_y<0:
            continue

        if det.keypoint_x>=tile_width:
            continue

        if det.keypoint_y>=tile_height:
            continue

        valid.append(det)

    return valid


def add_window_offset(
    detections,
    window:Window,
):

    for det in detections:

        det.x+=window.col_off
        det.y+=window.row_off

        det.keypoint_x+=window.col_off
        det.keypoint_y+=window.row_off

    return detections

"""
Post-processing utilities.
"""

from typing import List

from rasterio.windows import Window

from solution.parser import Detection


def reverse_letterbox(
    detections: List[Detection],
    scale: float,
    pad_x: int,
    pad_y: int,
):

    for det in detections:

        det.x=(det.x-pad_x)/scale
        det.y=(det.y-pad_y)/scale

        det.width/=scale
        det.height/=scale

        det.keypoint_x=(det.keypoint_x-pad_x)/scale
        det.keypoint_y=(det.keypoint_y-pad_y)/scale

    return detections


def clip_to_tile(
    detections,
    tile_width,
    tile_height,
):

    valid=[]

    for det in detections:

        if det.keypoint_x<0:
            continue

        if det.keypoint_y<0:
            continue

        if det.keypoint_x>=tile_width:
            continue

        if det.keypoint_y>=tile_height:
            continue

        valid.append(det)

    return valid


def add_window_offset(
    detections,
    window:Window,
):

    for det in detections:

        det.x+=window.col_off
        det.y+=window.row_off

        det.keypoint_x+=window.col_off
        det.keypoint_y+=window.row_off

    return detections