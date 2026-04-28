"""Tests for server/mods/origins.py - URL origin computation and normalization."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))

import pytest
from mods.origins import compute_local_origins, normalize_origins


class TestComputeLocalOrigins:
    def test_without_port(self):
        origins = compute_local_origins()
        assert "http://127.0.0.1" in origins
        assert "http://localhost" in origins
        assert "https://127.0.0.1" in origins
        assert "https://localhost" in origins
        assert len(origins) == 4

    def test_with_port(self):
        origins = compute_local_origins(port=18888)
        assert "http://127.0.0.1:18888" in origins
        assert "http://localhost:18888" in origins
        assert "https://127.0.0.1:18888" in origins
        assert "https://localhost:18888" in origins
        assert len(origins) == 4

    def test_different_ports(self):
        origins_8080 = compute_local_origins(port=8080)
        origins_3000 = compute_local_origins(port=3000)
        assert origins_8080 != origins_3000
        assert "http://127.0.0.1:8080" in origins_8080
        assert "http://127.0.0.1:3000" in origins_3000


class TestNormalizeOrigins:
    def test_basic_urls(self):
        result = normalize_origins(["https://example.com"])
        assert result == {"https://example.com"}

    def test_with_port(self):
        result = normalize_origins(["https://example.com:8080"])
        assert result == {"https://example.com:8080"}

    def test_strips_path(self):
        result = normalize_origins(["https://example.com/some/path"])
        assert result == {"https://example.com"}

    def test_multiple_origins(self):
        result = normalize_origins([
            "http://localhost:3000",
            "https://example.com:8080",
        ])
        assert result == {"http://localhost:3000", "https://example.com:8080"}

    def test_deduplication(self):
        result = normalize_origins([
            "https://example.com",
            "https://example.com/path",
        ])
        assert len(result) == 1

    def test_empty_scheme_raises(self):
        with pytest.raises(AssertionError):
            normalize_origins(["example.com"])
