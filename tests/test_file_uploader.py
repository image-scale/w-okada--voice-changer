"""Tests for server/restapi/mods/FileUploader.py - sanitize_filename function."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

from restapi.mods.FileUploader import sanitize_filename


class TestSanitizeFilename:
    def test_simple_filename(self):
        assert sanitize_filename("model.pth") == "model.pth"

    def test_strips_directory_traversal(self):
        assert sanitize_filename("../../etc/passwd") == "passwd"
        assert sanitize_filename("/absolute/path/file.txt") == "file.txt"

    def test_relative_path(self):
        assert sanitize_filename("some/dir/file.pth") == "file.pth"

    def test_long_filename_truncated(self):
        long_name = "a" * 300 + ".pth"
        result = sanitize_filename(long_name)
        assert len(result) <= 255
        assert result.endswith(".pth")

    def test_filename_at_limit(self):
        name = "a" * 251 + ".pth"  # exactly 255 chars
        result = sanitize_filename(name)
        assert len(result) == 255

    def test_empty_extension(self):
        name = "a" * 300
        result = sanitize_filename(name)
        assert len(result) <= 255
