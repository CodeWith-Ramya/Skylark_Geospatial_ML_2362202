"""
Manifest reader for Skylark GCP Inference Pipeline.
"""

from dataclasses import dataclass
from pathlib import Path
import json

import jsonschema

from solution.config import INPUT_SCHEMA_PATH


@dataclass
class Scene:
    scene_id: str
    raster_path: Path


def load_json(json_path: Path) -> dict:
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_manifest(manifest: dict) -> None:
    schema = load_json(INPUT_SCHEMA_PATH)
    jsonschema.validate(instance=manifest, schema=schema)


def load_manifest(manifest_path: Path):
    manifest = load_json(manifest_path)

    validate_manifest(manifest)

    manifest_dir = manifest_path.parent

    scenes = []

    for scene in manifest["scenes"]:

        raster_path = (manifest_dir / scene["raster_path"]).resolve()

        if not raster_path.exists():
            raise FileNotFoundError(
                f"Raster not found: {raster_path}"
            )

        scenes.append(
            Scene(
                scene_id=scene["scene_id"],
                raster_path=raster_path
            )
        )

    return scenes

"""
Manifest reader for Skylark GCP Inference Pipeline.
"""

from dataclasses import dataclass
from pathlib import Path
import json

import jsonschema

from solution.config import INPUT_SCHEMA_PATH


@dataclass
class Scene:
    scene_id: str
    raster_path: Path


def load_json(json_path: Path) -> dict:
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_manifest(manifest: dict) -> None:
    schema = load_json(INPUT_SCHEMA_PATH)
    jsonschema.validate(instance=manifest, schema=schema)


def load_manifest(manifest_path: Path):
    manifest = load_json(manifest_path)

    validate_manifest(manifest)

    manifest_dir = manifest_path.parent

    scenes = []

    for scene in manifest["scenes"]:

        raster_path = (manifest_dir / scene["raster_path"]).resolve()

        if not raster_path.exists():
            raise FileNotFoundError(
                f"Raster not found: {raster_path}"
            )

        scenes.append(
            Scene(
                scene_id=scene["scene_id"],
                raster_path=raster_path
            )
        )

    return scenes