"""RVCSettings dataclass."""
from dataclasses import dataclass


@dataclass
class RVCSettings:
    """RVC settings with defaults and type lists."""
    intData = []
    floatData = []
    strData = []
