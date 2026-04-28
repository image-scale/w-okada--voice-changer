"""RVCSettings dataclass."""
from dataclasses import dataclass, field
from typing import Dict


@dataclass
class RVCSettings:
    """RVC settings with defaults and type lists."""

    # Integer settings
    gpu: int = -9999
    dstId: int = 0
    tran: int = 12
    silenceFront: int = 1
    modelSamplingRate: int = 48000

    # Float settings
    indexRatio: float = 0.0
    protect: float = 0.5

    # String settings
    f0Detector: str = "rmvpe_onnx"

    # Dictionary settings
    speakers: Dict = field(default_factory=dict)

    # Type metadata for serialization/UI
    intData = ["gpu", "dstId", "tran", "silenceFront", "modelSamplingRate"]
    floatData = ["indexRatio", "protect"]
    strData = ["f0Detector"]
