"""ModelSample dataclasses and factory."""
from dataclasses import dataclass


@dataclass
class ModelSample:
    """Base model sample."""
    pass


@dataclass
class RVCModelSample:
    """RVC model sample."""
    pass


@dataclass
class DiffusionSVCModelSample:
    """Diffusion-SVC model sample."""
    pass


def generateModelSample(params):
    """Generate appropriate model sample from params."""
    raise NotImplementedError
