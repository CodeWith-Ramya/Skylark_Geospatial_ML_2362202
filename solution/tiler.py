"""
Tile generator for large GeoTIFF images.
"""

from typing import Iterator
from rasterio.windows import Window

from solution.config import TILE_SIZE, TILE_OVERLAP


class TileGenerator:

    def __init__(
        self,
        image_width: int,
        image_height: int,
        tile_size: int = TILE_SIZE,
        overlap: int = TILE_OVERLAP,
    ):

        self.image_width = image_width
        self.image_height = image_height
        self.tile_size = tile_size
        self.overlap = overlap
        self.stride = tile_size - overlap

    def generate(self) -> Iterator[Window]:

        y_positions = []

        y = 0
        while y + self.tile_size < self.image_height:
            y_positions.append(y)
            y += self.stride

        y_positions.append(max(0, self.image_height - self.tile_size))

        x_positions = []

        x = 0
        while x + self.tile_size < self.image_width:
            x_positions.append(x)
            x += self.stride

        x_positions.append(max(0, self.image_width - self.tile_size))

        for y in y_positions:
            for x in x_positions:

                yield Window(
                    col_off=x,
                    row_off=y,
                    width=min(self.tile_size, self.image_width - x),
                    height=min(self.tile_size, self.image_height - y),
                )

"""
Tile generator for large GeoTIFF images.
"""

from typing import Iterator
from rasterio.windows import Window

from solution.config import TILE_SIZE, TILE_OVERLAP


class TileGenerator:

    def __init__(
        self,
        image_width: int,
        image_height: int,
        tile_size: int = TILE_SIZE,
        overlap: int = TILE_OVERLAP,
    ):

        self.image_width = image_width
        self.image_height = image_height
        self.tile_size = tile_size
        self.overlap = overlap
        self.stride = tile_size - overlap

    def generate(self) -> Iterator[Window]:

        y_positions = []

        y = 0
        while y + self.tile_size < self.image_height:
            y_positions.append(y)
            y += self.stride

        y_positions.append(max(0, self.image_height - self.tile_size))

        x_positions = []

        x = 0
        while x + self.tile_size < self.image_width:
            x_positions.append(x)
            x += self.stride

        x_positions.append(max(0, self.image_width - self.tile_size))

        for y in y_positions:
            for x in x_positions:

                yield Window(
                    col_off=x,
                    row_off=y,
                    width=min(self.tile_size, self.image_width - x),
                    height=min(self.tile_size, self.image_height - y),
                )