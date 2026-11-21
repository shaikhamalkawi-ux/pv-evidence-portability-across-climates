# Project 66 — E7-F4 derived evidence and editorial source lock

**Paper:** *PV Laboratory Test Planning by Decision Task: A Retrospective Cross-Climate Audit of Reused Measurement Orders*.

**Status (22 November 2026):** editorial author-review E7-F4, not an accepted article, with **SUBMISSION HOLD** pending author identities and factual declarations. The technical paper's results and the 13 author-approved figures were not recalculated or altered for this editorial update. The physical instrument early-STOP claim remains **HOLD**.

## What this folder actually publishes

- `derived/e7_a1_numeric_assertions.csv`: **162 archived numerical cross-checks** from the independent E7-A1 derived-output audit. Its source was the earlier E7 manuscript, whose scientific data and equations were preserved in E7-F4.
- `derived/e7_a1_figure_text_assertions.csv`: **49 archived source/figure/narrative cross-checks** from the original E7-A1 audit. This predates the E7-F1 author-approved layout changes; the current 13 figure assets are separately SHA-locked in the manifest here.
- `derived/e7f4_approved_figures.csv`: the **13 SHA-256 figure identities** actually carried into E7-F4. No original source artwork or MDPI class/logo is redistributed in this directory.
- `derived/e7f4_bibliography_remapping.csv`: an editorial citation-number remapping ledger, not 56 external publisher DOI verifications.
- `derived/e7f4_release_provenance.json`: hashes of the current author-review TeX/PDF source and figure assets, without uploading the publisher template.
- `scripts/verify_public_ledgers.py`: dependency-free structural verifier for the above frozen records.

```bash
python reproducibility/E7F4/scripts/verify_public_ledgers.py
```

The verifier checks that the archived cross-check tables remain intact and match their declared result counts. **It is not a fresh raw-producer reconstruction**; the existing Stage-A 190-run and 32,400-pair derived ledger plus its independent replay route are at [`../../results`](../../results) and [`../../code/stageA_original`](../../code/stageA_original). The task reversal, graph audit and preference audit remain pinned at [`../R18`](../R18), [`../R20`](../R20), and [`../R21`](../R21). Stage-B exact-unit audit remains in [`../../stageB_derived_audit`](../../stageB_derived_audit).

## Public-release boundaries

The original third-party PV/logging, solar-weather and module characterization raw data, the NREL laboratory workbook, the exact published ESTI source power matrix, uncensored private source files and the MDPI journal template are **not present**. The separate Gate08 full perturbation ledgers and Stage S7 author-review support bundles were not released as part of this repository sync because their source-rights/documentation gates require further checks. Consult [`THIRD_PARTY_DATA.md`](../../THIRD_PARTY_DATA.md) for acquisition and licensing notes. An absent raw file is not evidence of a reproduced original producer measurement.

**No DOI, license grant, prospective field validation, calibrated instrument risk or measured lab-time savings is asserted by this E7-F4 metadata release.** Author identities and declarations remain subject to author confirmation; repository maintenance does not establish scientific authorship.
