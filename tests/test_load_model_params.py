"""Tests for server/voice_changer/utils/LoadModelParams.py - dataclasses."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from voice_changer.utils.LoadModelParams import LoadModelParamFile, LoadModelParams


class TestLoadModelParamFile:
    def test_create(self):
        f = LoadModelParamFile(name="model.pth", kind="rvcModel", dir="/tmp")
        assert f.name == "model.pth"
        assert f.kind == "rvcModel"
        assert f.dir == "/tmp"


class TestLoadModelParams:
    def test_create(self):
        file1 = LoadModelParamFile(name="m.pth", kind="rvcModel", dir="/tmp")
        params = LoadModelParams(
            voiceChangerType="RVC",
            slot=0,
            isSampleMode=False,
            sampleId="",
            files=[file1],
            params={"key": "value"},
        )
        assert params.voiceChangerType == "RVC"
        assert params.slot == 0
        assert len(params.files) == 1
        assert params.files[0].name == "m.pth"
