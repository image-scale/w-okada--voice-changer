"""ModelSlot dataclasses and I/O functions."""
import os
import json
from dataclasses import dataclass, field, asdict, fields
from typing import Optional, Dict, Any


@dataclass
class ModelSlot:
    """Base model slot."""
    slotIndex: int = -1
    voiceChangerType: Optional[str] = None
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)


@dataclass
class RVCModelSlot:
    """RVC model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "RVC"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=lambda: {0: "target"})
    modelFile: str = ""
    indexFile: str = ""
    f0: bool = True
    defaultProtect: float = 0.5
    version: str = "v2"
    embedder: str = ""
    samplingRate: int = 48000


@dataclass
class MMVCv13ModelSlot:
    """MMVC v13 model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "MMVCv13"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)
    modelFile: str = ""
    configFile: str = ""
    samplingRate: int = 24000


@dataclass
class MMVCv15ModelSlot:
    """MMVC v15 model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "MMVCv15"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)
    modelFile: str = ""
    configFile: str = ""


@dataclass
class SoVitsSvc40ModelSlot:
    """so-vits-svc-40 model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "so-vits-svc-40"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)
    modelFile: str = ""
    configFile: str = ""
    clusterFile: str = ""


@dataclass
class DDSPSVCModelSlot:
    """DDSP-SVC model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "DDSP-SVC"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)
    modelFile: str = ""
    configFile: str = ""
    acc: int = 20


@dataclass
class DiffusionSVCModelSlot:
    """Diffusion-SVC model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "Diffusion-SVC"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)
    modelFile: str = ""
    configFile: str = ""
    samplingRate: int = 44100


@dataclass
class BeatriceModelSlot:
    """Beatrice model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "Beatrice"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)
    modelFile: str = ""


@dataclass
class LLVCModelSlot:
    """LLVC model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "LLVC"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)
    modelFile: str = ""


@dataclass
class EasyVCModelSlot:
    """EasyVC model slot."""
    slotIndex: int = -1
    voiceChangerType: str = "EasyVC"
    name: str = ""
    description: str = ""
    credit: str = ""
    termsOfUseUrl: str = ""
    iconFile: str = ""
    speakers: Dict[int, str] = field(default_factory=dict)
    modelFile: str = ""


# Mapping from voiceChangerType to slot class
_SLOT_TYPE_MAP = {
    "RVC": RVCModelSlot,
    "MMVCv13": MMVCv13ModelSlot,
    "MMVCv15": MMVCv15ModelSlot,
    "so-vits-svc-40": SoVitsSvc40ModelSlot,
    "DDSP-SVC": DDSPSVCModelSlot,
    "Diffusion-SVC": DiffusionSVCModelSlot,
    "Beatrice": BeatriceModelSlot,
    "LLVC": LLVCModelSlot,
    "EasyVC": EasyVCModelSlot,
}


def loadSlotInfo(dir_path, slot_index):
    """Load slot info from directory.

    Args:
        dir_path: Base directory containing slot subdirectories.
        slot_index: The slot number to load.

    Returns:
        The appropriate ModelSlot subclass based on the saved voiceChangerType,
        or a base ModelSlot if the file doesn't exist.
    """
    slot_dir = os.path.join(dir_path, str(slot_index))
    params_file = os.path.join(slot_dir, "params.json")

    if not os.path.exists(params_file):
        return ModelSlot()

    with open(params_file, "r") as f:
        data = json.load(f)

    voice_changer_type = data.get("voiceChangerType")
    cls = _SLOT_TYPE_MAP.get(voice_changer_type, ModelSlot)

    # Get valid field names for the target class
    valid_fields = {f.name for f in fields(cls)}

    # Filter params to only include valid fields
    filtered_data = {k: v for k, v in data.items() if k in valid_fields}

    return cls(**filtered_data)


def saveSlotInfo(dir_path, slot_index, slot):
    """Save slot info to directory.

    Args:
        dir_path: Base directory containing slot subdirectories.
        slot_index: The slot number to save.
        slot: The ModelSlot instance to save.
    """
    slot_dir = os.path.join(dir_path, str(slot_index))
    params_file = os.path.join(slot_dir, "params.json")

    data = asdict(slot)

    with open(params_file, "w") as f:
        json.dump(data, f, indent=2)
