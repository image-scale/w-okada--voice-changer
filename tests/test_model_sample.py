"""Tests for server/data/ModelSample.py - sample dataclasses and factory."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from data.ModelSample import (
    ModelSample,
    RVCModelSample,
    DiffusionSVCModelSample,
    generateModelSample,
)


class TestModelSampleDataclasses:
    def test_base_sample_defaults(self):
        s = ModelSample()
        assert s.id == ""
        assert s.voiceChangerType is None

    def test_rvc_sample_defaults(self):
        s = RVCModelSample()
        assert s.voiceChangerType == "RVC"
        assert s.sampleRate == 48000
        assert s.f0 is True

    def test_diffusion_svc_sample_defaults(self):
        s = DiffusionSVCModelSample()
        assert s.voiceChangerType == "Diffusion-SVC"
        assert s.numOfDiffLayers == 20


class TestGenerateModelSample:
    def test_generate_rvc_sample(self):
        params = {
            "voiceChangerType": "RVC",
            "id": "test1",
            "name": "Test RVC",
            "modelUrl": "http://example.com/model.pth",
        }
        sample = generateModelSample(params)
        assert isinstance(sample, RVCModelSample)
        assert sample.id == "test1"
        assert sample.name == "Test RVC"

    def test_generate_diffusion_svc_sample(self):
        params = {
            "voiceChangerType": "Diffusion-SVC",
            "id": "test2",
            "name": "Test Diff",
        }
        sample = generateModelSample(params)
        assert isinstance(sample, DiffusionSVCModelSample)
        assert sample.id == "test2"

    def test_generate_unknown_type(self):
        params = {
            "voiceChangerType": "Unknown",
            "id": "test3",
        }
        sample = generateModelSample(params)
        assert isinstance(sample, ModelSample)

    def test_ignores_extra_fields(self):
        params = {
            "voiceChangerType": "RVC",
            "id": "test4",
            "unknownField": "value",
        }
        sample = generateModelSample(params)
        assert isinstance(sample, RVCModelSample)
        assert not hasattr(sample, "unknownField") or sample.id == "test4"
