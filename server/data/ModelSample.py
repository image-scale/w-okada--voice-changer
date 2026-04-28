"""ModelSample dataclasses and factory."""
from dataclasses import dataclass, fields
from typing import Optional


@dataclass
class ModelSample:
    """Base model sample."""
    id: str = ""
    voiceChangerType: Optional[str] = None
    name: str = ""
    modelUrl: str = ""
    indexUrl: str = ""
    featureUrl: str = ""
    icon: str = ""
    description: str = ""


@dataclass
class RVCModelSample:
    """RVC model sample."""
    id: str = ""
    voiceChangerType: str = "RVC"
    name: str = ""
    modelUrl: str = ""
    indexUrl: str = ""
    featureUrl: str = ""
    icon: str = ""
    description: str = ""
    sampleRate: int = 48000
    f0: bool = True
    embedder: str = ""


@dataclass
class DiffusionSVCModelSample:
    """Diffusion-SVC model sample."""
    id: str = ""
    voiceChangerType: str = "Diffusion-SVC"
    name: str = ""
    modelUrl: str = ""
    indexUrl: str = ""
    featureUrl: str = ""
    icon: str = ""
    description: str = ""
    numOfDiffLayers: int = 20


def generateModelSample(params):
    """Generate appropriate model sample from params.

    Args:
        params: Dictionary with voiceChangerType and other fields.

    Returns:
        An instance of the appropriate ModelSample subclass.
    """
    voice_changer_type = params.get("voiceChangerType", "")

    if voice_changer_type == "RVC":
        cls = RVCModelSample
    elif voice_changer_type == "Diffusion-SVC":
        cls = DiffusionSVCModelSample
    else:
        cls = ModelSample

    # Get valid field names for the target class
    valid_fields = {f.name for f in fields(cls)}

    # Filter params to only include valid fields
    filtered_params = {k: v for k, v in params.items() if k in valid_fields}

    return cls(**filtered_params)
