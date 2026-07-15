"""
ONNX Runtime inference engine.
"""

from pathlib import Path

import onnxruntime as ort
import numpy as np


class ONNXInference:

    def __init__(self, model_path: Path):

        self.session = ort.InferenceSession(
            str(model_path),
            providers=["CPUExecutionProvider"]
        )

        self.input_name = self.session.get_inputs()[0].name
        self.output_name = self.session.get_outputs()[0].name

    def predict(self, image: np.ndarray) -> np.ndarray:

        outputs = self.session.run(
            [self.output_name],
            {
                self.input_name: image
            }
        )

        return outputs[0]

"""
ONNX Runtime inference engine.
"""

from pathlib import Path

import onnxruntime as ort
import numpy as np


class ONNXInference:

    def __init__(self, model_path: Path):

        self.session = ort.InferenceSession(
            str(model_path),
            providers=["CPUExecutionProvider"]
        )

        self.input_name = self.session.get_inputs()[0].name
        self.output_name = self.session.get_outputs()[0].name

    def predict(self, image: np.ndarray) -> np.ndarray:

        outputs = self.session.run(
            [self.output_name],
            {
                self.input_name: image
            }
        )

        return outputs[0]