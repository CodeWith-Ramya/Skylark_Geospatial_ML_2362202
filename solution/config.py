"""
Global configuration for the Skylark GCP Inference Pipeline.

All project paths and configurable parameters are defined here.
"""

from pathlib import Path

# ---------------------------------------------------------
# Project Root
# ---------------------------------------------------------

# solution/
CURRENT_DIR = Path(__file__).resolve().parent

# starter_submission/
PROJECT_ROOT = CURRENT_DIR.parent

# ---------------------------------------------------------
# Data Directories
# ---------------------------------------------------------

DATA_DIR = PROJECT_ROOT / "data"

DEV_DIR = DATA_DIR / "developement"

TEST_DIR = DATA_DIR / "test"

MODEL_DIR = DATA_DIR / "model"

SCHEMA_DIR = PROJECT_ROOT / "schemas"

# ---------------------------------------------------------
# Model
# ---------------------------------------------------------

MODEL_PATH = MODEL_DIR / "gcp_pose.onnx"

MODEL_SPEC_PATH = MODEL_DIR / "model_spec.json"

# ---------------------------------------------------------
# JSON Schemas
# ---------------------------------------------------------

INPUT_SCHEMA_PATH = SCHEMA_DIR / "input_manifest.schema.json"

OUTPUT_SCHEMA_PATH = SCHEMA_DIR / "predictions.schema.json"

# ---------------------------------------------------------
# Development Manifest
# ---------------------------------------------------------

DEV_MANIFEST = DEV_DIR / "manifest.json"

TEST_MANIFEST = TEST_DIR / "manifest.json"

# ---------------------------------------------------------
# Output
# ---------------------------------------------------------

OUTPUT_FILE = PROJECT_ROOT / "predictions.json"

# ---------------------------------------------------------
# Inference Parameters
# ---------------------------------------------------------

MODEL_INPUT_SIZE = 640

CONFIDENCE_THRESHOLD = 0.30

NMS_IOU_THRESHOLD = 0.50

TILE_SIZE = 1024

TILE_OVERLAP = 128
