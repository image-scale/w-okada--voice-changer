"""Tests for server/voice_changer/VoiceChangerParamsManager.py - singleton pattern."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from voice_changer.VoiceChangerParamsManager import VoiceChangerParamsManager
from voice_changer.utils.VoiceChangerParams import VoiceChangerParams


class TestVoiceChangerParamsManager:
    def setup_method(self):
        VoiceChangerParamsManager._instance = None

    def test_singleton(self):
        mgr1 = VoiceChangerParamsManager.get_instance()
        mgr2 = VoiceChangerParamsManager.get_instance()
        assert mgr1 is mgr2

    def test_initial_params_is_none(self):
        mgr = VoiceChangerParamsManager.get_instance()
        assert mgr.params is None

    def test_set_params(self):
        mgr = VoiceChangerParamsManager.get_instance()
        params = VoiceChangerParams(
            model_dir="m", content_vec_500="a", content_vec_500_onnx="b",
            content_vec_500_onnx_on=False, hubert_base="c", hubert_base_jp="d",
            hubert_soft="e", nsf_hifigan="f", sample_mode="production",
            crepe_onnx_full="g", crepe_onnx_tiny="h", rmvpe="i",
            rmvpe_onnx="j", whisper_tiny="k",
        )
        mgr.setParams(params)
        assert mgr.params is params
        assert mgr.params.model_dir == "m"
