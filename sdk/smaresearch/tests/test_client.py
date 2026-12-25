"""Unit tests for smaresearch SDK (offline deterministic mocks + ORCID checksum verification)."""

from __future__ import annotations

import io
import json
import urllib.error
from typing import Any, Dict, Tuple
from unittest.mock import patch

import pytest

from smaresearch import SMAResearchClient, SMAResearchError, validate_orcid


class _FakeHTTPResponse:
    def __init__(self, payload: Any, status: int = 200) -> None:
        self.status = status
        self._raw = payload.encode("utf-8") if isinstance(payload, str) else json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._raw

    def __enter__(self) -> "_FakeHTTPResponse":
        return self

    def __exit__(self, *_: Any) -> None:
        return None


def _mock_urlopen(routes: Dict[str, Any]):
    captured: list[Tuple[str, str, bytes | None]] = []

    def _opener(req, timeout=30.0):
        captured.append((req.get_method(), req.full_url, req.data))
        for prefix, payload in routes.items():
            if prefix in req.full_url:
                if isinstance(payload, Exception):
                    raise payload
                return _FakeHTTPResponse(payload)
        raise urllib.error.HTTPError(req.full_url, 404, "Not Found", {}, io.BytesIO(b'{"detail":"not found"}'))

    return _opener, captured


def test_orcid_validation() -> None:
    assert validate_orcid("0000-0002-1825-0097") is True
    assert validate_orcid("https://orcid.org/0000-0001-5109-3700") is True
    assert validate_orcid("0000-0002-1694-233X") is True
    assert validate_orcid("0000-0002-1825-0098") is False  # wrong check digit
    assert validate_orcid("not-an-orcid") is False


def test_core_endpoints_and_axis_lookup() -> None:
    routes = {
        "/api/v2/stats": {"targets": 17770, "claims": 432332},
        "/api/v2/research/axis-dossiers": {
            "version": "test-v1",
            "axes": [
                {"id": "A01", "title": "SARM1 · axonal NADase"},
                {"id": "A21", "displayId": "A07.1", "title": "PERP structure"},
            ],
        },
        "/axes/a07.1-perp-nmj-axon/md/": "# A07.1 PERP\n\nContent",
        "/api/v2/search/unified": {"query": "PTPRB", "results": [{"symbol": "PTPRB"}]},
    }
    opener, captured = _mock_urlopen(routes)
    client = SMAResearchClient(base_url="https://sma-research.info")

    with patch("urllib.request.urlopen", side_effect=opener):
        assert client.stats()["targets"] == 17770
        perp = client.get_axis("a07.1")
        assert perp is not None and perp["id"] == "A21"
        assert client.get_axis("A999") is None
        md = client.get_axis_markdown("a07.1-perp-nmj-axon")
        assert md.startswith("# A07.1 PERP")
        res = client.search("PTPRB", limit=5)
        assert res["results"][0]["symbol"] == "PTPRB"

    assert any("q=PTPRB&limit=5" in url for _, url, _ in captured)


def test_tier1_tier2_modules_and_mcp() -> None:
    routes = {
        "/api/v2/falsifications/FALS-001": {"id": "FALS-001", "severity": "SPECIES_TRAP"},
        "/api/v2/falsifications": {"total": 74, "entries": [{"id": "FALS-001"}]},
        "/api/v2/atlas/gene/PERP": {"symbol": "PERP", "contrasts_count": 5},
        "/api/v2/combinations/matrix": {"combination_rows": [{"id": "combo_myostatin_muscle"}]},
        "/api/v2/targets/C1S/epitope-safety": {"symbol": "C1S", "critical_traps": ["p.Val327Leu"]},
        "/api/v2/safety/five-organ-twin": {"compartments": 5},
        "/api/v2/cis-regulatory/guides": {"total": 55, "license_track": "track_b_non_commercial"},
        "/api/v2/community/submissions/schema": {"auto_publish": False},
        "/api/v2/mcp": {"jsonrpc": "2.0", "id": 1, "result": {"tools": [{"name": "search_sma"}]}},
    }
    opener, captured = _mock_urlopen(routes)
    client = SMAResearchClient()

    with patch("urllib.request.urlopen", side_effect=opener):
        assert client.get_falsifications(axis="A01", severity="SPECIES_TRAP")["total"] == 74
        assert client.get_falsification("FALS-001")["severity"] == "SPECIES_TRAP"
        assert client.query_atlas_gene("PERP")["contrasts_count"] == 5
        assert len(client.get_combination_matrix()["combination_rows"]) == 1
        assert "p.Val327Leu" in client.get_epitope_safety("C1S")["critical_traps"]
        assert client.get_five_organ_twin()["compartments"] == 5
        assert client.get_cis_regulatory_guides(snp_clean_only=True)["total"] == 55
        assert client.get_community_submission_schema()["auto_publish"] is False
        tools = client.mcp_list_tools()
        assert tools["tools"][0]["name"] == "search_sma"

    mcp_calls = [body for m, url, body in captured if m == "POST" and url.endswith("/api/v2/mcp")]
    assert len(mcp_calls) == 1
    assert json.loads(mcp_calls[0].decode("utf-8"))["method"] == "tools/list"


def test_http_error_and_community_validation_guard() -> None:
    opener, _ = _mock_urlopen({"/api/v2/community/submissions": {"status": "accepted_for_moderation"}})
    client = SMAResearchClient()

    with pytest.raises(ValueError, match="Invalid ORCID"):
        client.submit_community_review({"orcid": "0000-0002-1825-0099", "submission_type": "challenge_claim"})

    with patch("urllib.request.urlopen", side_effect=opener):
        ok = client.submit_community_review({"orcid": "0000-0002-1825-0097", "submission_type": "commentary"})
        assert ok["status"] == "accepted_for_moderation"

        with pytest.raises(SMAResearchError) as exc_info:
            client.get_target("NONEXISTENT_GENE_XYZ")
        assert exc_info.value.status_code == 404
