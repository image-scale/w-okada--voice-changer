"""Tests for server/voice_changer/utils/Timer.py - Timer2 context manager."""
import sys
import os
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from voice_changer.utils.Timer import Timer2


class TestTimer2:
    def setup_method(self):
        Timer2.storedSecs = {}

    def test_disabled_timer(self):
        with Timer2("test", enalbe=False) as t:
            pass
        assert t.secs == 0
        assert t.msecs == 0

    def test_enabled_timer_measures_time(self):
        with Timer2("test", enalbe=True) as t:
            time.sleep(0.05)
        assert t.elapsed > 40  # should be ~50ms

    def test_record_lap(self):
        with Timer2("test", enalbe=True) as t:
            time.sleep(0.01)
            t.record("lap1")
            time.sleep(0.01)
            t.record("lap2")
        # Check that laps were recorded
        assert len(Timer2.storedSecs) > 0

    def test_disabled_record(self):
        with Timer2("test", enalbe=False) as t:
            t.record("lap1")
        # Should not crash, storedSecs should remain empty
        assert len(Timer2.storedSecs) == 0
