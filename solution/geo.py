"""
Geospatial coordinate conversion utilities.
"""

from typing import Tuple

import rasterio
from pyproj import Transformer


class GeoConverter:
    """
    Convert raster pixel coordinates to geographic coordinates.
    """

    def __init__(self, dataset: rasterio.DatasetReader):

        self.dataset = dataset

        self.transform = dataset.transform

        self.crs = dataset.crs

        if self.crs is None:
            raise ValueError("Raster CRS is missing.")

        self.transformer = Transformer.from_crs(
            self.crs,
            "EPSG:4326",
            always_xy=True,
        )

    def pixel_to_map(
        self,
        x: float,
        y: float,
    ) -> Tuple[float, float]:
        """
        Convert image pixel coordinates to map coordinates.
        """

        map_x, map_y = rasterio.transform.xy(
            self.transform,
            y,
            x,
            offset="center",
        )

        return float(map_x), float(map_y)

    def pixel_to_latlon(
        self,
        x: float,
        y: float,
    ) -> Tuple[float, float]:
        """
        Convert image pixel coordinates to latitude and longitude.
        """

        map_x, map_y = self.pixel_to_map(x, y)

        lon, lat = self.transformer.transform(
            map_x,
            map_y,
        )

        return float(lat), float(lon)

"""
Geospatial coordinate conversion utilities.
"""

from typing import Tuple

import rasterio
from pyproj import Transformer


class GeoConverter:
    """
    Convert raster pixel coordinates to geographic coordinates.
    """

    def __init__(self, dataset: rasterio.DatasetReader):

        self.dataset = dataset

        self.transform = dataset.transform

        self.crs = dataset.crs

        if self.crs is None:
            raise ValueError("Raster CRS is missing.")

        self.transformer = Transformer.from_crs(
            self.crs,
            "EPSG:4326",
            always_xy=True,
        )

    def pixel_to_map(
        self,
        x: float,
        y: float,
    ) -> Tuple[float, float]:
        """
        Convert image pixel coordinates to map coordinates.
        """

        map_x, map_y = rasterio.transform.xy(
            self.transform,
            y,
            x,
            offset="center",
        )

        return float(map_x), float(map_y)

    def pixel_to_latlon(
        self,
        x: float,
        y: float,
    ) -> Tuple[float, float]:
        """
        Convert image pixel coordinates to latitude and longitude.
        """

        map_x, map_y = self.pixel_to_map(x, y)

        lon, lat = self.transformer.transform(
            map_x,
            map_y,
        )

        return float(lat), float(lon)