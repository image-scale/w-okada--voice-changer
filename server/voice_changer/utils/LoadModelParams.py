"""LoadModelParams dataclasses."""
from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class LoadModelParamFile:
    """Single file parameter for model loading."""
    name: str
    kind: str
    dir: str


@dataclass
class LoadModelParams:
    """Model loading parameters."""
    voiceChangerType: str
    slot: int
    isSampleMode: bool
    sampleId: str
    files: List[LoadModelParamFile]
    params: Dict[str, Any]
