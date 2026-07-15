"""
Image preprocessing.
"""

from typing import Tuple

import cv2
import numpy as np

from solution.config import MODEL_INPUT_SIZE


def normalize_image(image: np.ndarray):

    if image.dtype == np.uint8:
        image = image.astype(np.float32) / 255.0

    elif image.dtype == np.uint16:
        image = image.astype(np.float32) / 65535.0

    else:
        image = image.astype(np.float32)

        maximum = image.max()

        if maximum > 1:
            image /= maximum

    return image


def letterbox(
    image: np.ndarray,
    new_shape=(MODEL_INPUT_SIZE, MODEL_INPUT_SIZE),
    color=(114,114,114),
):

    h,w=image.shape[:2]

    scale=min(new_shape[0]/h,new_shape[1]/w)

    nh=int(round(h*scale))
    nw=int(round(w*scale))

    resized=cv2.resize(image,(nw,nh))

    dh=new_shape[0]-nh
    dw=new_shape[1]-nw

    top=int(round(dh/2-0.1))
    bottom=int(round(dh/2+0.1))

    left=int(round(dw/2-0.1))
    right=int(round(dw/2+0.1))

    padded=cv2.copyMakeBorder(
        resized,
        top,
        bottom,
        left,
        right,
        cv2.BORDER_CONSTANT,
        value=color
    )

    return padded,scale,left,top


def preprocess(image):

    image,scale,pad_x,pad_y=letterbox(image)

    image=normalize_image(image)

    image=np.transpose(image,(2,0,1))

    image=np.expand_dims(image,0)

    image=np.ascontiguousarray(image,dtype=np.float32)

    return image,scale,pad_x,pad_y

"""
Image preprocessing.
"""

from typing import Tuple

import cv2
import numpy as np

from solution.config import MODEL_INPUT_SIZE


def normalize_image(image: np.ndarray):

    if image.dtype == np.uint8:
        image = image.astype(np.float32) / 255.0

    elif image.dtype == np.uint16:
        image = image.astype(np.float32) / 65535.0

    else:
        image = image.astype(np.float32)

        maximum = image.max()

        if maximum > 1:
            image /= maximum

    return image


def letterbox(
    image: np.ndarray,
    new_shape=(MODEL_INPUT_SIZE, MODEL_INPUT_SIZE),
    color=(114,114,114),
):

    h,w=image.shape[:2]

    scale=min(new_shape[0]/h,new_shape[1]/w)

    nh=int(round(h*scale))
    nw=int(round(w*scale))

    resized=cv2.resize(image,(nw,nh))

    dh=new_shape[0]-nh
    dw=new_shape[1]-nw

    top=int(round(dh/2-0.1))
    bottom=int(round(dh/2+0.1))

    left=int(round(dw/2-0.1))
    right=int(round(dw/2+0.1))

    padded=cv2.copyMakeBorder(
        resized,
        top,
        bottom,
        left,
        right,
        cv2.BORDER_CONSTANT,
        value=color
    )

    return padded,scale,left,top


def preprocess(image):

    image,scale,pad_x,pad_y=letterbox(image)

    image=normalize_image(image)

    image=np.transpose(image,(2,0,1))

    image=np.expand_dims(image,0)

    image=np.ascontiguousarray(image,dtype=np.float32)

    return image,scale,pad_x,pad_y