"""Tests for server/voice_changer/RVC/RVCSettings.py - settings dataclass."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from voice_changer.RVC.RVCSettings import RVCSettings


class TestRVCSettings:
    def test_defaults(self):
        s = RVCSettings()
        assert s.gpu == -9999
        assert s.dstId == 0
        assert s.f0Detector == "rmvpe_onnx"
        assert s.tran == 12
        assert s.protect == 0.5
        assert s.silenceFront == 1
        assert s.modelSamplingRate == 48000
        assert s.speakers == {}

    def test_custom_values(self):
        s = RVCSettings(gpu=0, tran=24, protect=0.3)
        assert s.gpu == 0
        assert s.tran == 24
        assert s.protect == 0.3

    def test_int_data_list(self):
        assert "gpu" in RVCSettings.intData
        assert "tran" in RVCSettings.intData
        assert "dstId" in RVCSettings.intData

    def test_float_data_list(self):
        assert "indexRatio" in RVCSettings.floatData
        assert "protect" in RVCSettings.floatData

    def test_str_data_list(self):
        assert "f0Detector" in RVCSettings.strData
