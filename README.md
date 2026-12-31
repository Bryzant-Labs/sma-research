# SMA Research Platform — Open Computational, Structural & Multi-Omics Evidence Commons (`2026-12-31`)

> **Live Platform:** <https://sma-research.info>  
> **Companion Zenodo-Ready Open-Data Release (`v2026.12.31`):** <https://github.com/Bryzant-Labs/sma-research-open-data>  
> **Disease Scope:** Exclusively **5q Spinal Muscular Atrophy** (`MONDO:0019079`, `ORPHA:70`, `MeSH:D009134`, locus `5q13.2`; causal gene `SMN1` `ENSG00000172062` / `HGNC:11117`, strictly distinct from modifier paralog `SMN2` `ENSG00000205571` / `HGNC:11118`). Never alpha smooth muscle actin (`ACTA2` / alpha-SMA).  
> **Epistemic Scope:** Computational, structural, literature, and public-omics reanalysis only. Negative results, confounders, and falsifications are published with equal prominence. **Zero experimental wet-lab hits are claimed (`0/3` own functional SMA hits to date); no medical or clinical claims are made.**

---

## Year-End `2026-12-31` Live Platform Snapshot

| Pillar | Live Endpoint / Dataset | Verified Year-End `2026-12-31` Status |
|---|---|---|
| **Open-SMA-Atlas `V19.4`** | <https://sma-research.info/atlas/> · `/api/v2/atlas/*` | **`124`** harmonized cohorts (`5q-SMA` strictly segregated from Non-5q/Non-SMA), **`15,734`** indexed genes, **`3,215`** longitudinal CSF proteomics proteins (full `347/347` `PXD054900` raw reanalysis), **`68`** falsification benchmarks, **`13`** CSF proteolysis profiles, **`7`** adult SMA III translation audits, **`29`** OPT-C genetic modifiers, **`21,793`** PostgreSQL-served public rows |
| **57 Canonical Research Axes (`v15p3`)** | <https://sma-research.info/axes/> | **`57/57`** live public English dossiers (`H1=14`, `H2=26`, `H3=10`, `H4=7`), **`201/201`** complete Open Targets `26.12` target profiles, `A57` Non-5q disorders strictly segregated, `v15p3` public hygiene & scientific QA verified |
| **Explicit-Solvent Molecular Dynamics** | <https://sma-research.info/md-sim/> · `/api/v2/md/completed` | **`1,705`** public OpenMM explicit-solvent MD runs (`129,169.35 ns` total), including all **`37` Track-A Public MIT `V232_R8` Marathon MD Seals (`17,350.0 ns`, Dec 27–31, 2026)** across positive, conditional, hold, and erratum outcomes |
| **Public Read-Only MCP & Open API** | <https://sma-research.info/api/v2/mcp> · `/api/v2/openapi.json` | **`15`** unauthenticated read-only MCP tools + full Open-SMA-Atlas REST API + `/llms.txt` / `/llms-full.txt` discovery index |
| **Open-Data Verification Suite** | <https://github.com/Bryzant-Labs/sma-research-open-data> | Zero-dependency Python verifier (`29` release files, `17/17` export-firewall unit tests, `0` violations across `CC BY 4.0` / `MIT`) |

---

## Key Scientific & Computational Advances (`Dec 2026`)

### 1. Adult Post-SMN Residual Pathology & Raw CSF Proteomics (`Open-SMA-Atlas V19.4`)
- **Full `347/347` `PXD054900` Raw Orbitrap Reanalysis + Longitudinal `M0–M42` Audit:** Identified a dual-domain split on dystroglycan (`DAG1`: mature post-mucin `alpha-DG-C` `aa 490-626` vs flat pre-furin `alpha-DG-N`) and mathematically resolved `114` LFQ/TMT sign flips (`Q_ALB` blood-CSF barrier adjustment resolves `65/114` overall and `8/8` flagship markers).
- **Barrier Confounder Demotion & Non-Monotonicity Check:** Controlling for `Q_ALB` demoted `38` plasma-leakage complement/acute-phase proteins out of intrathecal progressive status, leaving `FCGBP` and `APOD` as confirmed intrathecal progressive worsening markers. In an independent `130`-run longitudinal raw MS reanalysis (`Sage + FDRBench 0.158%` FDP), `0/11` tested proteins behaved strictly monotonically from `M10` to `M42`, with **`LGALS3BP`** emerging as the sole continuous early-plus-late responder (`p = 0.0012 / 0.0115`).
- **5-Layer Human Nerve–NMJ–Muscle Triangulation:** Integrated human spinal cord snRNA-seq (`GSE190442`), deep single-soma DRG (`GSE249746`), treated pediatric `SMA II` muscle (`GSE252128`, mean age `12.75y`), adult SMA III CSF cohorts, and `11`-muscle quantitative MRI (`Zenodo 7685405`) alongside strictly segregated Non-SMA comparators (`LGMD R9`, `DM1`, human muscle disuse/denervation).

### 2. Track-A `V232_R8` Explicit-Solvent Marathon MD (`37` Seals, `17,350 ns`) & First Official `OpenFE 1.13.0` Alchemical RBFE
All `37` Marathon MD seals use Track-A public starting structures (`Boltz-2.2.1` / `OpenDDE-v2`, MIT) and explicit-solvent OpenMM (`Amber14 ff14SB`, `GAFF2 AM1-BCC`, `TIP3P`, `150 mM NaCl`, seed-level independent replicate statistics). Highlights (strictly computational model findings requiring experimental verification):

- **`A08` (`MAP3K5/ASK1`) — First Official `OpenFE 1.13.0` Alchemical RBFE Milestone:** Achiral `ASK1G98_0146` preserved predicted `hASK1` affinity relative to `ASK1G95_0121` (`ddG = -0.495 +/- 0.761 kcal/mol`) while showing strong predicted alchemical selectivity against **`hDYRK1A` (`dddG = -3.45 +/- 0.96 kcal/mol`)** and **`hGSK3B` (`dddG = -4.05 +/- 1.43 kcal/mol`)**, complemented by a 6-kinase paralog benchmark against clinical reference selonsertib (`ASK1G95_0121` Seal `#14` `600 ns` `1.394 A`, `ASK1G47_0041` Seal `#15` `900 ns` `1.168 A`; mandatory biochemical counter-panel `hASK1/hASK2/hASK3/JNK3/DYRK1A/GSK3B/MuSK`).
- **`A07` (`MUSK` NMJ Signaling) — Quaternary `12xCYX` Sub-Angstrom Lock (Seal `#26`, `450 ns`):** `A07G3_BG_04_119` held sub-Angstrom interface stability (`0.871 A`, `f_native = 0.823`, `12/12` extracellular disulfides intact, zero steric clash with `LRP4` or `Agrin-z8`, `p = 0.0266` vs `REV` control).
- **`A09` (`HDAC6-CD2` `+Zn2+`) — Enantiomeric `(R) >> (S)` Class-I Selectivity Law (Seals `#27`, `#34`, `#35`, `#36`):** True `(R)-HDAC6G89_0138` (Seal `#27`, `450 ns`) locked `3/3` in `hHDAC6_CD2` (`1.951 A`) while ejecting `3/3` from off-target `hHDAC1` (`6.148 A`, Welch `p = 0.0015`), whereas `(S)-HDAC6G97_0157` (Seal `#34`) and achiral `HDAC6G88_0014` (Seal `#36`) retained `hHDAC1 Zn2+` in `2/3` seeds.
- **`A48` (`SOCS3-SH2`) — Matched-Box Anion + Neutral Protonation Series (Seals `#04`, `#29`, `#37`, `2,850 ns` combined):** Oral lead `SOCS3G17_0034` showed `6/6` on-target lock vs `6/6` `hSOCS1`/`hSTAT3` ejection as anion (Seal `#04`, `1,200 ns`) and `9/9` off-target ejection as neutral `q=0` (Seal `#37`, `1,050 ns`), **while Seal `#37` uncovered a critical `q=-1` anion engagement on `hSHP2_NSH2` (`PTPN11`, `p = 0.0010 / 0.0017`) triggering a mandatory Stage-1 SHP2 counter-screen.** VHH `A48_W27s2P116S` (Seal `#29`, `600 ns`) cleared all `4` arms (`hSOCS3 == mSocs3 p = 0.878` vs `hSOCS1 p = 0.0007` and `REV p = 0.0004`, gated on intracellular delivery).
- **`A05` (`KEAP1`), `A01` (`SARM1`), `A10` (`CAPN2`), `A45/A49` (`CGAS`), `A46` (`PDE4B`):** `A05_W39s8_0CMC_P103A` VHH (Seal `#22`, `p = 0.0204` vs `hKLHL20`), `A01_W22s7` VHH (Seal `#30`), `HCGASG34_0023` `(R)` small molecule (Seal `#32`), `A10_W35s6_0CMC` FL700 VHH (Seal `#33`, conditional pass pending `REV` stickiness benchmark), and `PDE4BG14_0001` (Seal `#25`, human/mouse `PDE4B` parity, `PDE4D` kinetic-trap hold).

---

## Honest Falsifications, Corrections & Active Guardrails (`R45–R49`)

Publishing what **fails** is central to this project. Major late-2026 corrections and kills include:

- **`A38 W30_s16_0CMC` Red-Team Stop (`Dec 2026`):** Despite passing human `hC1s` vs `REV` MD and dynamically proving the `mC1s` mouse translation cliff (`21.47 A`, `p = 0.0413`, Seal `#28`), red-teaming identified `CDR3 Arg105-Leu106` cross-reactivity across `hC1s/hC1r/hMASP1/hMASP2` plus cleavage liability. Held pending orthogonal redesign.
- **`A48 SOCS3G17_0034` `hSHP2_NSH2` Anion Gate (Seal `#37`, `R49`):** Deprotonated `q=-1` species engages `hSHP2_NSH2`; direct SHP2 biochemical counter-screen mandatory.
- **Boltz-2 `42.7%` 3D Chiral-Inversion Preflight Gate (`Seal #35` Erratum):** Fleet-wide audit of `765` chiral complexes uncovered `42.7%` silent stereochemical inversion during unverified structure generation (`Seal #35 HDAC6_RGLY_4SO2NME2` demoted/killed); 3D CIP stereochemistry verification is now mandatory preflight.
- **`A05` Oral & VHH Negative Seals (`#01`, `#02`, `#07`, `#10`, `#11`, `#18`, `#21`, `#31`), `A02 PDK4_3ET_32NM` (`#20`, `hPDK1` tighter `p = 0.0246`), & `A16 hTfR1` (`#19`):** Published openly in `/md-sim/` and `sma-research-open-data`.
- **`R48` NanoString Floor-1 Scaling Kill-Switch:** Withdrew serum prioritization claims for `ITGAM`, `C1QB`, and `SOD2` after identifying a `+0.318..+0.325 log2` floor-1 scaling artifact on below-background counts.
- **Primary-Source Metadata & Clinical Corrections:** `A21 PERP Arg143` corrected from `6/6` to `5/6` (`p = 0.0152`); `PERP rs648802` RNA coverage separated from germline DNA genotyping (`gnomAD v4 ~56.2%`); `GSE252128` corrected to pediatric (`mean 12.75y`, `FDR = 0.537`); canine `PXD036748` CSF quarantined; `A24` apitegromab (`Isembyld`) 13 Aug 2026 EMA withdrawal attributed accurately to Catalent Indiana GMP inspection rather than efficacy; `A51` Cystatin-C elevation corrected to `irrespective of treatment (p < 0.0001)`; historical `ROCK2`/`LIMK2` hypotheses retired from active lead prioritization following human NMD self-falsification (`UPF1 p = 0.743`, `9` Open Targets safety flags).

See [`CHANGELOG_2026_12_31.md`](CHANGELOG_2026_12_31.md) and [`sma-research-open-data`](https://github.com/Bryzant-Labs/sma-research-open-data) for the complete structured tables and reproducible verification scripts.

---

## Programmatic Access & Python SDK

- **Remote MCP Server (`15` read-only tools):** `https://sma-research.info/api/v2/mcp`
- **REST API v2 & OpenAPI Spec:** `https://sma-research.info/api/v2/openapi.json`
- **Python SDK (`sdk/`):** Lightweight client for querying axes, Atlas genes/cohorts/proteomics, benchmarks, falsifications, and completed MD runs.
- **Responsible Biodesign Policy:** See [`RESPONSIBLE_BIODESIGN_POLICY.md`](RESPONSIBLE_BIODESIGN_POLICY.md).

---

## Repository Structure

```text
sma-research/
  README.md                       Year-End 2026-12-31 platform & research overview
  CHANGELOG_2026_12_31.md         Year-End 2026 open-science milestone & falsification log
  CITATION.cff                    CFF 1.2.0 citation metadata (v2026.12.31)
  RESPONSIBLE_BIODESIGN_POLICY.md Pre-publication dual-use and biodesign guardrails
  sdk/                            Python SDK & Colab quickstart
  fair/                           FAIR metadata descriptors
  campaigns/                      Historical campaign records and logs
  findings/                       Chronological computational discovery notes
  qms/                            Quality management and historical corrections log
  scripts/                        Analysis and utility scripts
```

---

## Citation

```text
Fischer, C. (2026). SMA Research Platform: Open Computational, Structural &
Multi-Omics Evidence Commons for 5q Spinal Muscular Atrophy (v2026.12.31).
Bryzant Labs. https://github.com/Bryzant-Labs/sma-research
```

Machine-readable metadata: [`CITATION.cff`](CITATION.cff)

## License

- Documentation & derived scientific data: [Creative Commons Attribution 4.0 International (CC-BY-4.0)](LICENSE)
- Software & verification code: MIT License

## Contact

Christian Fischer — Bryzant Labs — `christian@sma-research.info` — <https://sma-research.info>

---

*All findings are computational and hypothesis-generating only. No clinical or therapeutic claims are made without independent experimental validation.*
