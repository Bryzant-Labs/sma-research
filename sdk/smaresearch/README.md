# `smaresearch` — Python SDK & MCP Client for SMA Research Platform

Official lightweight, zero-dependency Python client for [https://sma-research.info](https://sma-research.info) — an open computational, structural, and literature evidence resource dedicated exclusively to **5q Spinal Muscular Atrophy** (`MONDO:0019079`, `ORPHA:70`, `MeSH:D009134`; strictly distinct from alpha-SMA / `ACTA2`).

## Installation

```bash
pip install -e .
```

Requires Python 3.9+ and uses only the Python standard library (zero third-party runtime dependencies).

## Quick Start

```python
from smaresearch import SMAResearchClient

with SMAResearchClient() as client:
    # 1. Platform stats & grounded overview
    print(client.stats())

    # 2. Fetch curated research axis dossier (JSON or clean Markdown)
    sarm1 = client.get_axis("A01")
    print(sarm1["title"], "->", sarm1["summary"][:200])

    # 3. Unified search across axes, targets, AF3 structures, MD, trials & datasets
    hits = client.search("PTPRB")

    # 4. Query Open-SMA-Atlas v2.1, Falsification Ledger, and Combination Matrix
    falsifications = client.get_falsifications()
    combo_matrix = client.get_combination_matrix()
    atlas_perp = client.query_atlas_gene("PERP")

    # 5. Call the public read-only Streamable HTTP MCP server directly
    tools = client.mcp_list_tools()
```

## Licensing & Epistemic Scope

- **SDK Code:** `AGPL-3.0-or-later`
- **Track A Open Data (`CC BY 4.0`):** Axis summaries, literature/trial/biomarker catalogs, falsification ledger, combination matrix, and open-engine outputs (`OpenMM`, `OpenFE`, `tmol`, `OrbMol-v2`, `Boltz-2`, `RF3`, `OpenFold3`).
- **Track B Non-Commercial Academic Only:** Derived `AlphaFold 3` views/metrics, `SimpleFold2-3B` (Apple `LICENSE_MODEL`), `AlphaFold Kinome` (`CC BY-NC 4.0`), and `AlphaGenome 2` cis-regulatory predictions.
- Computational predictions are hypothesis-generating research outputs and do not constitute clinical or medical advice.
