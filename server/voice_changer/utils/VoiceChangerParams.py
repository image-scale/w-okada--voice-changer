"""VoiceChangerParams dataclass."""
from dataclasses import dataclass


@dataclass
class VoiceChangerParams:
    """Parameters for voice changer configuration."""
    model_dir: str
    content_vec_500: str
    content_vec_500_onnx: str
    content_vec_500_onnx_on: bool
    hubert_base: str
    hubert_base_jp: str
    hubert_soft: str
    nsf_hifigan: str
    sample_mode: str
    crepe_onnx_full: str
    crepe_onnx_tiny: str
    rmvpe: str
    rmvpe_onnx: str
    whisper_tiny: str
