"""Lightweight, zero-dependency Python client for https://sma-research.info (REST API v2 + Remote MCP)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Iterable, List, Optional

DEFAULT_BASE_URL = "https://sma-research.info"
DEFAULT_TIMEOUT = 30.0
DEFAULT_USER_AGENT = "smaresearch-python/0.2.0 (+https://sma-research.info/api-guide/)"

_ORCID_RE = re.compile(r"^(\d{4})-(\d{4})-(\d{4})-(\d{3}[\dX])$")


class SMAResearchError(RuntimeError):
    """Raised when an API or MCP call to sma-research.info fails."""

    def __init__(self, message: str, status_code: Optional[int] = None, url: Optional[str] = None, body: str = "") -> None:
        super().__init__(message)
        self.status_code = status_code
        self.url = url
        self.body = body


def validate_orcid(orcid: str) -> bool:
    """Validate an ORCID iD syntax and ISO 7064 11,2 Mod 11-2 check digit."""
    clean = orcid.strip().removeprefix("https://orcid.org/").removeprefix("http://orcid.org/")
    if not _ORCID_RE.match(clean):
        return False
    digits = clean.replace("-", "")
    total = 0
    for ch in digits[:-1]:
        total = (total + int(ch)) * 2
    remainder = total % 11
    result = (12 - remainder) % 11
    expected = "X" if result == 10 else str(result)
    return digits[-1] == expected


class SMAResearchClient:
    """Read-only researcher client for SMA Research Platform REST API v2 and Remote MCP.

    Strictly scoped to 5q Spinal Muscular Atrophy (MONDO:0019079, ORPHA:70, MeSH:D009134).
    """

    def __init__(
        self,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        user_agent: str = DEFAULT_USER_AGENT,
        mcp_path: str = "/api/v2/mcp",
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = float(timeout)
        self.user_agent = user_agent
        self.mcp_path = mcp_path
        self._rpc_id = 0

    def __enter__(self) -> "SMAResearchClient":
        return self

    def __exit__(self, *_: Any) -> None:
        return None

    # ---- low-level HTTP helpers ----

    def _build_url(self, path: str, params: Optional[Dict[str, Any]] = None) -> str:
        full = f"{self.base_url}/{path.lstrip('/')}"
        if params:
            cleaned: List[tuple[str, str]] = []
            for key, val in params.items():
                if val is None:
                    continue
                if isinstance(val, bool):
                    cleaned.append((key, "true" if val else "false"))
                elif isinstance(val, (list, tuple)):
                    for item in val:
                        if item is not None:
                            cleaned.append((key, str(item)))
                else:
                    cleaned.append((key, str(val)))
            if cleaned:
                full = f"{full}?{urllib.parse.urlencode(cleaned)}"
        return full

    def _request_raw(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json_body: Optional[Dict[str, Any]] = None,
        accept: str = "application/json",
    ) -> str:
        url = self._build_url(path, params=params)
        data: Optional[bytes] = None
        headers = {
            "User-Agent": self.user_agent,
            "Accept": accept,
        }
        if json_body is not None:
            data = json.dumps(json_body).encode("utf-8")
            headers["Content-Type"] = "application/json"

        req = urllib.request.Request(url, data=data, headers=headers, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace")[:500]
            raise SMAResearchError(
                f"HTTP {exc.code} for {method.upper()} {url}: {err_body}",
                status_code=exc.code,
                url=url,
                body=err_body,
            ) from exc
        except urllib.error.URLError as exc:
            raise SMAResearchError(f"Network error for {url}: {exc.reason}", url=url) from exc

    def _get_json(self, path: str, params: Optional[Dict[str, Any]] = None) -> Any:
        raw = self._request_raw("GET", path, params=params, accept="application/json")
        try:
            return json.loads(raw)
        except json.JSONDecodeError as exc:
            raise SMAResearchError(f"Invalid JSON returned from {path}: {exc}", url=self._build_url(path, params), body=raw[:300]) from exc

    # ---- Core Platform & Axes ----

    def stats(self) -> Dict[str, Any]:
        """Return high-level platform counts."""
        return self._get_json("/api/v2/stats")

    def knowledge_overview(self) -> Dict[str, Any]:
        """Return grounded findings, contradictions, quarantine, and ontology breakdown."""
        return self._get_json("/api/v2/knowledge/overview")

    def list_axes(self) -> Dict[str, Any]:
        """Return the complete 46-axis dossier payload (version, updatedAt, axes)."""
        return self._get_json("/api/v2/research/axis-dossiers")

    def get_axis(self, axis_id: str) -> Optional[Dict[str, Any]]:
        """Find a single axis dossier by canonical or legacy ID (case-insensitive, e.g. 'A01', 'A21')."""
        needle = axis_id.strip().upper()
        payload = self.list_axes()
        for axis in payload.get("axes", []):
            candidates = {
                str(axis.get("id", "")).upper(),
                str(axis.get("displayId", "")).upper(),
                str(axis.get("legacyId", "")).upper(),
            }
            if needle in candidates:
                return axis
        return None

    def get_axis_markdown(self, slug: str) -> str:
        """Fetch the clean Markdown mirror for a canonical axis slug (e.g. 'a07.1-perp-nmj-axon')."""
        clean_slug = slug.strip("/")
        return self._request_raw("GET", f"/axes/{clean_slug}/md/", accept="text/markdown")

    # ---- Search ----

    def search(self, query: str, limit: int = 20) -> Dict[str, Any]:
        """Run unified search across axes, targets, structures, MD, trials, datasets, and corpus."""
        return self._get_json("/api/v2/search/unified", params={"q": query, "limit": limit})

    # ---- Targets, Scores & Exports ----

    def list_targets(
        self,
        role: Optional[str] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> Dict[str, Any]:
        """List targets with optional role filter (e.g. 'primary_sma', 'sma_adjacent')."""
        return self._get_json("/api/v2/targets/page", params={"role": role, "limit": limit, "offset": offset})

    def get_target(self, symbol: str) -> Dict[str, Any]:
        """Fetch curated molecular target metadata by gene symbol (e.g. 'SMN1', 'MUSK', 'PTPRB')."""
        return self._get_json(f"/api/v2/targets/symbol/{urllib.parse.quote(symbol.strip())}")

    def get_target_deep_dive(self, target_id: str) -> Dict[str, Any]:
        """Fetch claims, hypotheses, drugs, trials, and network edges for a target UUID."""
        return self._get_json(f"/api/v2/targets/{urllib.parse.quote(target_id.strip())}/deep-dive")

    def export_target_bibtex(self, symbol: str) -> str:
        """Export PubMed/DOI citations for a target in BibTeX format."""
        return self._request_raw(
            "GET",
            f"/api/v2/export/target/{urllib.parse.quote(symbol.strip())}",
            params={"fmt": "bibtex"},
            accept="application/x-bibtex",
        )

    def get_target_scores(self, mode: str = "discovery", limit: int = 25, offset: int = 0) -> Dict[str, Any]:
        """Return multi-dimensional target prioritization scores ('discovery' or 'clinical')."""
        return self._get_json("/api/v2/scores", params={"mode": mode, "limit": limit, "offset": offset})

    # ---- Structures & Molecular Dynamics ----

    def list_af3_structures(
        self,
        axis: Optional[str] = None,
        q: Optional[str] = None,
        limit: int = 25,
        offset: int = 0,
    ) -> Dict[str, Any]:
        """Query the AlphaFold 3 derived structure & PAE catalog (Track B non-commercial derived views)."""
        return self._get_json("/api/v2/af3/jobs", params={"axis": axis, "q": q, "limit": limit, "offset": offset})

    def list_md_simulations(self, limit: int = 25) -> Dict[str, Any]:
        """Fetch completed explicit-solvent and lipid-bilayer OpenMM MD runs."""
        return self._get_json("/api/v2/md/completed", params={"limit": limit})

    def list_binding_pockets(self, symbol: Optional[str] = None) -> Any:
        """Fetch P2Rank 2.5.1 predicted binding pockets (all or filtered by gene symbol)."""
        if symbol:
            return self._get_json(f"/api/v2/pockets/{urllib.parse.quote(symbol.strip())}")
        return self._get_json("/api/v2/pockets")

    # ---- Clinical Trials, Drugs, Models & Biomarkers ----

    def list_drugs(self, approval_status: Optional[str] = None, limit: int = 100) -> Any:
        """List approved SMN therapies, clinical investigational drugs, and screened records."""
        return self._get_json("/api/v2/drugs", params={"approval_status": approval_status, "limit": limit})

    def list_trials(self, limit: int = 50, offset: int = 0) -> Any:
        """List ClinicalTrials.gov 5q SMA studies."""
        return self._get_json("/api/v2/trials", params={"limit": limit, "offset": offset})

    def get_biomarkers(self) -> Dict[str, Any]:
        """Fetch curated SMA molecular, electrophysiological, imaging, and functional biomarkers."""
        return self._get_json("/api/v2/biomarker/catalog")

    def get_mouse_models(self) -> Dict[str, Any]:
        """Fetch curated preclinical SMA mouse model comparator."""
        return self._get_json("/api/v2/models/mouse")

    def get_splice_benchmark(self) -> Dict[str, Any]:
        """Fetch SMN2 exon-7/intron splice variant benchmark summary."""
        return self._get_json("/api/v2/splice/benchmark/stats")

    # ---- Tier 1 & Tier 2 Researcher Modules ----

    def get_falsifications(
        self,
        axis: Optional[str] = None,
        category: Optional[str] = None,
        severity: Optional[str] = None,
        q: Optional[str] = None,
        limit: int = 100,
        offset: int = 0,
    ) -> Any:
        """Fetch the SMA Falsification & Kill-Switch Ledger (species traps, negative controls, retractions)."""
        return self._get_json(
            "/api/v2/falsifications",
            params={"axis": axis, "category": category, "severity": severity, "q": q, "limit": limit, "offset": offset},
        )

    def get_falsification(self, falsification_id: str) -> Dict[str, Any]:
        """Fetch a single curated falsification entry by ID (e.g. 'FALS-001')."""
        return self._get_json(f"/api/v2/falsifications/{urllib.parse.quote(falsification_id.strip())}")

    def get_atlas_summary(self) -> Dict[str, Any]:
        """Fetch Open-SMA-Atlas v2.1 single-cell, Lamina IX spatial, and post-SMN cohort summary."""
        return self._get_json("/api/v2/atlas/summary")

    def query_atlas_gene(self, symbol: str) -> Dict[str, Any]:
        """Query Open-SMA-Atlas v2.1 expression and post-SMN residual pathology for a single gene."""
        return self._get_json(f"/api/v2/atlas/gene/{urllib.parse.quote(symbol.strip())}")

    def get_cis_regulatory_guides(
        self,
        gene: Optional[str] = None,
        axis: Optional[str] = None,
        cas_enzyme: Optional[str] = None,
        snp_clean_only: Optional[bool] = None,
        q: Optional[str] = None,
    ) -> Any:
        """Fetch SNP-clean cCRE sgRNA catalog (Track B AlphaGenome 2 non-commercial attribution)."""
        return self._get_json(
            "/api/v2/cis-regulatory/guides",
            params={"gene": gene, "axis": axis, "cas_enzyme": cas_enzyme, "snp_clean_only": snp_clean_only, "q": q},
        )

    def get_cis_regulatory_gene(self, symbol: str) -> Dict[str, Any]:
        """Fetch cis-regulatory tracks and guides for a specific gene symbol."""
        return self._get_json(f"/api/v2/cis-regulatory/gene/{urllib.parse.quote(symbol.strip())}")

    def get_epitope_safety(self, symbol: str) -> Dict[str, Any]:
        """Fetch gnomAD v4 5-ancestry epitope polymorphism safety profile for a target gene."""
        return self._get_json(f"/api/v2/targets/{urllib.parse.quote(symbol.strip())}/epitope-safety")

    def get_five_organ_twin(self) -> Dict[str, Any]:
        """Fetch the 5-organ pediatric (<24 mo) and chronic SMA combination safety firewall."""
        return self._get_json("/api/v2/safety/five-organ-twin")

    def get_combination_matrix(self) -> Dict[str, Any]:
        """Fetch the curated Post-SMN Combination-Therapy Matrix."""
        return self._get_json("/api/v2/combinations/matrix")

    # ---- Community Validation Submission (Moderated Queue) ----

    def get_community_submission_schema(self) -> Dict[str, Any]:
        """Fetch the live validation & moderation contract for community submissions."""
        return self._get_json("/api/v2/community/submissions/schema")

    def submit_community_review(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Submit a moderated peer commentary, claim challenge, hypothesis adoption, or wet-lab validation.

        Validates ORCID checksum locally when provided before sending to POST /api/v2/community/submissions.
        """
        orcid = payload.get("orcid")
        if orcid and not validate_orcid(str(orcid)):
            raise ValueError(f"Invalid ORCID iD or check digit: {orcid!r}")
        raw = self._request_raw("POST", "/api/v2/community/submissions", json_body=payload)
        return json.loads(raw)

    # ---- Public Remote MCP (Streamable HTTP JSON-RPC 2.0) ----

    def _mcp_rpc(self, method: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        self._rpc_id += 1
        envelope: Dict[str, Any] = {
            "jsonrpc": "2.0",
            "id": self._rpc_id,
            "method": method,
            "params": params or {},
        }
        raw = self._request_raw("POST", self.mcp_path, json_body=envelope)
        parsed = json.loads(raw)
        if "error" in parsed and parsed["error"] is not None:
            err = parsed["error"]
            raise SMAResearchError(f"MCP error {err.get('code')}: {err.get('message')}", body=json.dumps(err))
        return parsed.get("result", parsed)

    def mcp_list_tools(self) -> Dict[str, Any]:
        """Discover available read-only tools from the public Streamable HTTP MCP endpoint."""
        return self._mcp_rpc("tools/list")

    def mcp_call_tool(self, name: str, arguments: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Invoke a read-only tool on the public Streamable HTTP MCP endpoint."""
        return self._mcp_rpc("tools/call", {"name": name, "arguments": arguments or {}})
