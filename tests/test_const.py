"""Tests for server/const.py - enums, constants, and utility functions."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from const import (
    EnumInferenceTypes,
    SERVER_DEVICE_SAMPLE_RATES,
    MAX_SLOT_NUM,
    RVC_MODEL_DIRNAME,
    getSampleJsonAndModelIds,
    STORED_SETTING_FILE,
    TMP_DIR,
)


class TestEnumInferenceTypes:
    def test_enum_values_exist(self):
        assert EnumInferenceTypes.pyTorchRVC.value == "pyTorchRVC"
        assert EnumInferenceTypes.onnxRVC.value == "onnxRVC"
        assert EnumInferenceTypes.easyVC.value == "easyVC"

    def test_enum_member_count(self):
        members = list(EnumInferenceTypes)
        assert len(members) == 10

    def test_enum_from_value(self):
        t = EnumInferenceTypes("pyTorchRVCv2")
        assert t == EnumInferenceTypes.pyTorchRVCv2


class TestConstants:
    def test_server_device_sample_rates(self):
        assert isinstance(SERVER_DEVICE_SAMPLE_RATES, list)
        assert 48000 in SERVER_DEVICE_SAMPLE_RATES
        assert all(isinstance(r, int) for r in SERVER_DEVICE_SAMPLE_RATES)

    def test_max_slot_num(self):
        assert MAX_SLOT_NUM == 500

    def test_rvc_model_dirname(self):
        assert RVC_MODEL_DIRNAME == "rvc"

    def test_stored_setting_file(self):
        assert STORED_SETTING_FILE == "stored_setting.json"

    def test_tmp_dir_created(self):
        assert os.path.isdir(TMP_DIR)


class TestGetSampleJsonAndModelIds:
    def test_production_mode(self):
        urls, models = getSampleJsonAndModelIds("production")
        assert len(urls) == 3
        assert all("huggingface" in u for u in urls)
        assert len(models) > 0

    def test_test_official_mode(self):
        urls, models = getSampleJsonAndModelIds("testOfficial")
        assert len(urls) == 2
        assert len(models) == 8

    def test_unknown_mode(self):
        urls, models = getSampleJsonAndModelIds("nonexistent")
        assert urls == []
        assert models == []

    def test_test_ddpn_torch_mode(self):
        urls, models = getSampleJsonAndModelIds("testDDPNTorch")
        assert len(urls) == 2
        assert len(models) == 6

    def test_test_ddpn_onnx_mode(self):
        urls, models = getSampleJsonAndModelIds("testDDPNONNX")
        assert len(urls) == 2
        assert len(models) == 6

    def test_test_onnx_full_mode(self):
        urls, models = getSampleJsonAndModelIds("testONNXFull")
        assert len(urls) == 2
        assert len(models) == 10
