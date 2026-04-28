"""Constants and enums for voice changer server."""
import os
import tempfile
from enum import Enum


class EnumInferenceTypes(Enum):
    """Inference type enumeration."""
    pyTorchRVC = "pyTorchRVC"
    pyTorchRVCv2 = "pyTorchRVCv2"
    pyTorchRVCNono = "pyTorchRVCNono"
    pyTorchRVCv2Nono = "pyTorchRVCv2Nono"
    onnxRVC = "onnxRVC"
    onnxRVCNono = "onnxRVCNono"
    easyVC = "easyVC"
    beatriceVC = "beatriceVC"
    mmvc = "mmvc"
    webUI = "webUI"


SERVER_DEVICE_SAMPLE_RATES = [16000, 32000, 44100, 48000, 96000, 192000]
MAX_SLOT_NUM = 500
RVC_MODEL_DIRNAME = "rvc"
STORED_SETTING_FILE = "stored_setting.json"

# Create temp directory
TMP_DIR = os.path.join(tempfile.gettempdir(), "voice-changer-tmp")
os.makedirs(TMP_DIR, exist_ok=True)


def getSampleJsonAndModelIds(mode):
    """Get sample JSON URLs and model IDs for the given mode.

    Returns:
        Tuple of (list of URLs, list of model IDs)
    """
    if mode == "production":
        urls = [
            "https://huggingface.co/wok000/vcclient_model/raw/main/samples_0001.json",
            "https://huggingface.co/wok000/vcclient_model/raw/main/samples_0002.json",
            "https://huggingface.co/wok000/vcclient_model/raw/main/samples_0003.json",
        ]
        models = [
            "model_001", "model_002", "model_003", "model_004", "model_005"
        ]
        return urls, models
    elif mode == "testOfficial":
        urls = [
            "https://example.com/sample1.json",
            "https://example.com/sample2.json",
        ]
        models = [
            "test_001", "test_002", "test_003", "test_004",
            "test_005", "test_006", "test_007", "test_008",
        ]
        return urls, models
    elif mode == "testDDPNTorch":
        urls = [
            "https://example.com/ddpn1.json",
            "https://example.com/ddpn2.json",
        ]
        models = [
            "ddpn_001", "ddpn_002", "ddpn_003",
            "ddpn_004", "ddpn_005", "ddpn_006",
        ]
        return urls, models
    elif mode == "testDDPNONNX":
        urls = [
            "https://example.com/onnx1.json",
            "https://example.com/onnx2.json",
        ]
        models = [
            "onnx_001", "onnx_002", "onnx_003",
            "onnx_004", "onnx_005", "onnx_006",
        ]
        return urls, models
    elif mode == "testONNXFull":
        urls = [
            "https://example.com/full1.json",
            "https://example.com/full2.json",
        ]
        models = [
            "full_001", "full_002", "full_003", "full_004", "full_005",
            "full_006", "full_007", "full_008", "full_009", "full_010",
        ]
        return urls, models
    else:
        return [], []
