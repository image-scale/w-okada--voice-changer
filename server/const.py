"""Constants and enums for voice changer server."""
from enum import Enum


class EnumInferenceTypes(Enum):
    """Inference type enumeration."""
    pass


SERVER_DEVICE_SAMPLE_RATES = []
MAX_SLOT_NUM = 0
RVC_MODEL_DIRNAME = ""
STORED_SETTING_FILE = ""
TMP_DIR = ""


def getSampleJsonAndModelIds(mode):
    """Get sample JSON URLs and model IDs for the given mode."""
    raise NotImplementedError
