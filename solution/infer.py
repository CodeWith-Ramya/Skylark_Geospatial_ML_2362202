"""
Main inference pipeline for Skylark GCP Detection.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from solution.config import CONFIDENCE_THRESHOLD
from solution.manifest import load_manifest
from solution.raster import RasterReader
from solution.tiler import TileGenerator
from solution.preprocess import preprocess
from solution.inference import ONNXInference
from solution.parser import parse_predictions
from solution.filters import confidence_filter
from solution.nms import non_maximum_suppression
from solution.postprocess import (
    reverse_letterbox,
    clip_to_tile,
    add_window_offset,
)
from solution.fusion import fuse_duplicates
from solution.geo import GeoConverter
from solution.output import (
    create_detection,
    create_scene,
    write_predictions,
)


def main():

    parser = argparse.ArgumentParser(
        description="Skylark GCP Inference Pipeline"
    )

    parser.add_argument(
        "--manifest",
        type=Path,
        required=True,
    )

    parser.add_argument(
        "--model",
        type=Path,
        required=True,
    )

    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )

    args = parser.parse_args()

    scenes = load_manifest(args.manifest)

    model = ONNXInference(args.model)

    output_scenes = []

    for scene in scenes:

        try:

            print(f"Processing {scene.scene_id}")

            scene_detections = []

            with RasterReader(scene.raster_path) as raster:

                geo = GeoConverter(raster.dataset)

                tile_generator = TileGenerator(
                    raster.width,
                    raster.height,
                )

                # Part 2 starts here...
                for window in tile_generator.generate():

                    # Read one tile from the GeoTIFF
                    tile = raster.read_window(window)

                    # Skip empty tiles
                    if tile.size == 0:
                        continue

                    # Preprocess for ONNX
                    input_tensor, scale, pad_x, pad_y = preprocess(tile)

                    # Run inference
                    model_output = model.predict(input_tensor)

                    # Parse raw model output
                    detections = parse_predictions(model_output)

                    # Confidence filtering
                    detections = confidence_filter(
                        detections,
                        CONFIDENCE_THRESHOLD,
                    )

                    # Non-Maximum Suppression
                    detections = non_maximum_suppression(detections)

                    # Convert coordinates back to tile coordinates
                    detections = reverse_letterbox(
                        detections,
                        scale,
                        pad_x,
                        pad_y,
                    )

                    # Remove detections outside the tile
                    detections = clip_to_tile(
                        detections,
                        tile.shape[1],
                        tile.shape[0],
                    )

                    # Convert tile coordinates to full raster coordinates
                    detections = add_window_offset(
                        detections,
                        window,
                    )

                    # Collect detections for this scene
                    scene_detections.extend(detections)

                # Merge duplicate detections from overlapping tiles
                scene_detections = fuse_duplicates(scene_detections)

                scene_predictions = []

                # Convert pixel coordinates to geographic coordinates
                for detection in scene_detections:

                    latitude, longitude = geo.pixel_to_latlon(
                        detection.keypoint_x,
                        detection.keypoint_y,
                    )

                    scene_predictions.append(
                        create_detection(
                            detection=detection,
                            latitude=latitude,
                            longitude=longitude,
                        )
                    )

                output_scenes.append(
                    create_scene(
                        scene.scene_id,
                        scene_predictions,
                    )
                )

        except Exception as e:
            print(f"Failed to process {scene.scene_id}: {e}")

    # Write final predictions.json
    write_predictions(
        output_scenes,
        args.output,
    )

    print(f"\nPredictions saved to: {args.output}")




if __name__ == "__main__":
    main()