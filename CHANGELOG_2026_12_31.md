# Year-End `2026-12-31` Open-Science Release Log

This release synchronizes the public GitHub repositories (`Bryzant-Labs/sma-research` and `Bryzant-Labs/sma-research-open-data`) with the live production deployment at <https://sma-research.info>.

## 1. Live Platform & Data Milestones
- **`Open-SMA-Atlas V19.4` live in PostgreSQL 16 + FastAPI + Next.js** (<https://sma-research.info/atlas/>):
  - `124` harmonized cohorts (`5q-SMA` direct cohorts strictly separated from Non-5q/Non-SMA comparators), `15,734` indexed genes, `3,215` CSF proteomics proteins (`347/347` `PXD054900` raw Orbitrap files reanalyzed), `68` method/omics/clinical benchmarks, `13` CSF proteolysis isoform profiles, `7` adult SMA III human translation audits, `29` OPT-C genetic modifiers, and `21,793` total public rows.
  - Full zero-key REST API (`/api/v2/atlas/*`) and `15`-tool Remote MCP server (<https://sma-research.info/api/v2/mcp>).
- **`57/57` Live Research Axis Dossiers (`v15p3`)** (<https://sma-research.info/axes/>):
  - Completed public hygiene scrub and scientific QA corrections (`A21` `GSE252128` mean age `12.75y` & `rs648802` gnomAD `~56.2%` RNA-vs-DNA separation; `A24` `Isembyld` 13 Aug 2026 EMA withdrawal Catalent Indiana GMP attribution; `A51` Asselman et al. Cystatin-C `irrespective of treatment p < 0.0001`).
- **`37` Track-A Public MIT `V232_R8` Marathon MD Seals Live in `/md-sim/`** (<https://sma-research.info/md-sim/>):
  - Added all `37` explicit-solvent OpenMM MD seals (`17,350.0 ns`, Dec 27–31, 2026; `1,668 -> 1,705` public MD runs, `129,169.35 ns` total; `11` `stable`, `18` `moderate`, `8` `unstable`), preserving all `1,668` prior public runs byte-for-byte.
  - Complete tabular CSV/JSON summaries published in `Bryzant-Labs/sma-research-open-data` (`data/track_a_v232r8_37seals_md_summary_v2026.12.31.{csv,json}`).

## 2. Computational Milestones
- **First Official `OpenFE 1.13.0` Alchemical RBFE (`A08` `MAP3K5/ASK1`):** Achiral `ASK1G98_0146` preserved `hASK1` affinity (`ddG = -0.495 +/- 0.761 kcal/mol` vs `ASK1G95_0121`) and predicted strong selectivity against `hDYRK1A` (`dddG = -3.45 +/- 0.96 kcal/mol`) and `hGSK3B` (`dddG = -4.05 +/- 1.43 kcal/mol`), accompanied by a 6-kinase paralog benchmark vs clinical reference selonsertib (`hASK1/hASK2/hASK3/JNK3/DYRK1A/GSK3B/MuSK` enzymatic IC50 panel mandatory before advancement).
- **Quaternary `A07` MuSK–LRP4–Agrin (`12xCYX`, `0.871 A`, Seal `#26`), `A09` `(R)-HDAC6G89_0138` (`p = 0.0015` vs `hHDAC1`, Seal `#27`), and `A48` `W27s2P116S` 4-Arm VHH (Seal `#29`).**

## 3. Honest Falsifications, Negative Seals & Guardrails (`R45–R49`)
- **`A38 W30_s16_0CMC` Red-Team Hold:** Predicted `CDR3 Arg105-Leu106` cross-reactivity across `hC1s/hC1r/hMASP1/hMASP2` plus cleavage liability (held pending orthogonal redesign); Seal `#28` dynamically confirmed the `mC1s` mouse cliff (`21.47 A`, `p = 0.0413`).
- **`A48 SOCS3G17_0034` `hSHP2_NSH2` Anion Watch (Seal `#37`, `R49`):** Neutral `q=0` ejected in `9/9` off-target seeds, but deprotonated `q=-1` engaged `hSHP2_NSH2` (`p = 0.0010 / 0.0017`), requiring a Stage-1 SHP2 counter-screen.
- **`A09` `(R) >> (S)` Class-I Stereo Law & `42.7%` Boltz-2 Chiral-Inversion Gate (Seals `#34–#36`):** `(S)-HDAC6G97_0157` and achiral `HDAC6G88_0014` retained `hHDAC1 Zn2+` in `2/3` seeds; `Seal #35` (`HDAC6_RGLY_4SO2NME2`) demoted/killed after catching a pre-gate `(R)->(S)` inversion.
- **`Q_ALB` Barrier Confounding & `M10->M42` Non-Monotonicity:** `38` plasma-leakage proteins demoted (`FCGBP`, `APOD` confirmed intrathecal progressive); `0/11` proteins strictly monotonic through `M42` in `130`-run longitudinal raw MS reanalysis (`LGALS3BP` sole continuous early+late responder `p = 0.0012 / 0.0115`); Heidelberg/Essen adult CSF independence explicitly marked `UNVERIFIED`.
- **Guardrail `R48` NanoString Floor-1 Scaling Kill:** Withdrew serum prioritization claims for `ITGAM`, `C1QB`, and `SOD2`.
- **Metadata & Species Hygiene:** `A21 PERP Arg143` corrected to `5/6` (`p = 0.0152`); `PXD036748` canine CSF quarantined; `GSE252128` corrected to pediatric (`mean 12.75y`).

*Computational model and public-omics reanalysis findings only; zero own functional SMA wet-lab hits to date (`0/3`).*
