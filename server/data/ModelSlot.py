"""ModelSlot dataclasses and I/O functions."""
from dataclasses import dataclass


@dataclass
class ModelSlot:
    """Base model slot."""
    pass


@dataclass
class RVCModelSlot:
    """RVC model slot."""
    pass


@dataclass
class MMVCv13ModelSlot:
    """MMVC v13 model slot."""
    pass


@dataclass
class MMVCv15ModelSlot:
    """MMVC v15 model slot."""
    pass


@dataclass
class SoVitsSvc40ModelSlot:
    """so-vits-svc-40 model slot."""
    pass


@dataclass
class DDSPSVCModelSlot:
    """DDSP-SVC model slot."""
    pass


@dataclass
class DiffusionSVCModelSlot:
    """Diffusion-SVC model slot."""
    pass


@dataclass
class BeatriceModelSlot:
    """Beatrice model slot."""
    pass


@dataclass
class LLVCModelSlot:
    """LLVC model slot."""
    pass


@dataclass
class EasyVCModelSlot:
    """EasyVC model slot."""
    pass


def loadSlotInfo(dir_path, slot_index):
    """Load slot info from directory."""
    raise NotImplementedError


def saveSlotInfo(dir_path, slot_index, slot):
    """Save slot info to directory."""
    raise NotImplementedError
