"""Tests for server/voice_changer/utils/VoiceChangerParams.py - VoiceChangerParams dataclass."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from voice_changer.utils.VoiceChangerParams import VoiceChangerParams


class TestVoiceChangerParams:
    def test_create_instance(self):
        params = VoiceChangerParams(
            model_dir="models",
            content_vec_500="cv500.pt",
            content_vec_500_onnx="cv500.onnx",
            content_vec_500_onnx_on=True,
            hubert_base="hubert.pt",
            hubert_base_jp="hubert_jp.pt",
            hubert_soft="hubert_soft.pt",
            nsf_hifigan="nsf.pt",
            sample_mode="production",
            crepe_onnx_full="crepe_full.onnx",
            crepe_onnx_tiny="crepe_tiny.onnx",
            rmvpe="rmvpe.pt",
            rmvpe_onnx="rmvpe.onnx",
            whisper_tiny="whisper.pt",
        )
        assert params.model_dir == "models"
        assert params.content_vec_500_onnx_on is True
        assert params.sample_mode == "production"

    def test_fields_exist(self):
        fields = VoiceChangerParams.__dataclass_fields__
        expected = [
            "model_dir", "content_vec_500", "content_vec_500_onnx",
            "content_vec_500_onnx_on", "hubert_base", "hubert_base_jp",
            "hubert_soft", "nsf_hifigan", "sample_mode",
            "crepe_onnx_full", "crepe_onnx_tiny", "rmvpe",
            "rmvpe_onnx", "whisper_tiny",
        ]
        for f in expected:
            assert f in fields
