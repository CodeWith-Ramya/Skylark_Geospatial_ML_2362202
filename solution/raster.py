"""
Raster reader for Skylark GCP Inference Pipeline.
"""

from pathlib import Path

import numpy as np
import rasterio
from rasterio.windows import Window


class RasterReader:
    def __init__(self, raster_path: Path):
        self.raster_path = raster_path
        self.dataset = rasterio.open(raster_path)

    @property
    def width(self):
        return self.dataset.width

    @property
    def height(self):
        return self.dataset.height

    @property
    def transform(self):
        return self.dataset.transform

    @property
    def crs(self):
        return self.dataset.crs

    @property
    def count(self):
        return self.dataset.count

    def read_window(self, window: Window) -> np.ndarray:
        image = self.dataset.read(window=window)

        # Convert (Bands, Height, Width) -> (Height, Width, Bands)
        image = np.moveaxis(image, 0, -1)

        # Handle different band counts
        if image.shape[2] == 1:
            image = np.repeat(image, 3, axis=2)

        elif image.shape[2] > 3:
            image = image[:, :, :3]

        return image

    def close(self):
        self.dataset.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
