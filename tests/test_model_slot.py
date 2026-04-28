"""Tests for server/data/ModelSlot.py - dataclass definitions and slot I/O."""
import sys
import os
import json
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from data.ModelSlot import (
    ModelSlot,
    RVCModelSlot,
    MMVCv13ModelSlot,
    MMVCv15ModelSlot,
    SoVitsSvc40ModelSlot,
    DDSPSVCModelSlot,
    DiffusionSVCModelSlot,
    BeatriceModelSlot,
    LLVCModelSlot,
    EasyVCModelSlot,
    loadSlotInfo,
    saveSlotInfo,
)
from dataclasses import asdict


class TestModelSlotDataclasses:
    def test_base_model_slot_defaults(self):
        slot = ModelSlot()
        assert slot.slotIndex == -1
        assert slot.voiceChangerType is None
        assert slot.name == ""
        assert slot.speakers == {}

    def test_rvc_model_slot_defaults(self):
        slot = RVCModelSlot()
        assert slot.voiceChangerType == "RVC"
        assert slot.modelFile == ""
        assert slot.f0 is True
        assert slot.defaultProtect == 0.5
        assert slot.version == "v2"
        assert slot.speakers == {0: "target"}

    def test_mmvc_v13_defaults(self):
        slot = MMVCv13ModelSlot()
        assert slot.voiceChangerType == "MMVCv13"
        assert slot.samplingRate == 24000

    def test_mmvc_v15_defaults(self):
        slot = MMVCv15ModelSlot()
        assert slot.voiceChangerType == "MMVCv15"

    def test_sovits_svc40_defaults(self):
        slot = SoVitsSvc40ModelSlot()
        assert slot.voiceChangerType == "so-vits-svc-40"

    def test_ddsp_svc_defaults(self):
        slot = DDSPSVCModelSlot()
        assert slot.voiceChangerType == "DDSP-SVC"
        assert slot.acc == 20

    def test_diffusion_svc_defaults(self):
        slot = DiffusionSVCModelSlot()
        assert slot.voiceChangerType == "Diffusion-SVC"
        assert slot.samplingRate == 44100

    def test_beatrice_defaults(self):
        slot = BeatriceModelSlot()
        assert slot.voiceChangerType == "Beatrice"

    def test_llvc_defaults(self):
        slot = LLVCModelSlot()
        assert slot.voiceChangerType == "LLVC"

    def test_easyvc_defaults(self):
        slot = EasyVCModelSlot()
        assert slot.voiceChangerType == "EasyVC"

    def test_asdict_roundtrip(self):
        slot = RVCModelSlot(name="test_model", modelFile="model.pth")
        d = asdict(slot)
        assert d["name"] == "test_model"
        assert d["modelFile"] == "model.pth"
        assert d["voiceChangerType"] == "RVC"


class TestLoadSlotInfo:
    def test_missing_file_returns_empty_slot(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            slot = loadSlotInfo(tmpdir, 0)
            assert isinstance(slot, ModelSlot)
            assert slot.voiceChangerType is None

    def test_load_rvc_slot(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            slot_dir = os.path.join(tmpdir, "0")
            os.makedirs(slot_dir)
            data = {"voiceChangerType": "RVC", "name": "test", "modelFile": "m.pth", "f0": True}
            with open(os.path.join(slot_dir, "params.json"), "w") as f:
                json.dump(data, f)
            slot = loadSlotInfo(tmpdir, 0)
            assert isinstance(slot, RVCModelSlot)
            assert slot.name == "test"
            assert slot.modelFile == "m.pth"

    def test_load_beatrice_slot(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            slot_dir = os.path.join(tmpdir, "5")
            os.makedirs(slot_dir)
            data = {"voiceChangerType": "Beatrice", "name": "bea", "modelFile": "b.bin"}
            with open(os.path.join(slot_dir, "params.json"), "w") as f:
                json.dump(data, f)
            slot = loadSlotInfo(tmpdir, 5)
            assert isinstance(slot, BeatriceModelSlot)


class TestSaveSlotInfo:
    def test_save_and_reload(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            slot_dir = os.path.join(tmpdir, "0")
            os.makedirs(slot_dir)
            original = RVCModelSlot(name="saved_model", modelFile="saved.pth")
            saveSlotInfo(tmpdir, 0, original)

            # Verify file was written
            json_path = os.path.join(slot_dir, "params.json")
            assert os.path.exists(json_path)

            # Reload and verify
            loaded = loadSlotInfo(tmpdir, 0)
            assert isinstance(loaded, RVCModelSlot)
            assert loaded.name == "saved_model"
            assert loaded.modelFile == "saved.pth"
