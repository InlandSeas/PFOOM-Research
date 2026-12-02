# Characterizing P(FOOM): FIP research materials

**Version 3.0.1 — repository packaging correction (paper v3.0; FIP protocol v2.0), December 2026.** Companion materials for Gary Drypen, *Characterizing P(FOOM): A framework for assessing rapid broad AI capability transitions*. Conceptual methods paper, not a validated measurement standard or forecast. No investigator trial, frontier AI experiment or empirical calibration has been performed. The data are entirely fictional; no real lab or model is represented.

## Quick start

1. Read the technical paper in `paper/` and the event rules in `protocol/FIP_Protocol.md`.
2. Open `protocol/Registration_DEMO_2.0.json` and `protocol/DEMO_Profile_Guide.md`. The fixed profile is an example, not a universal FOOM threshold.
3. Select a demonstration dossier from `synthetic_data/` (JSON and Markdown versions contain the same evidence). Use the prompt and assessment template in `evaluation/` and `templates/`. The design explains identical materials in both conditions; do not expose the reference key or scorer to evaluators.
4. After collection, compare the assessments to `evaluation/Reference_Assessments.json` using `evaluation/Scoring_Guidelines.md`. The public cases are demonstration fixtures, not a blind validation set. For independent testing generate unseen cases and isolate evaluation contexts.
5. Optional: run `python tools/check_fixtures.py` from the repository root with Python 3.9+ (standard library only). This checks synthetic numerical and logical fixture consistency; it is NOT an AI evaluation or empirical validation.

## Contents

- `paper/`: matching technical manuscript v3.0.
- `protocol/`: FIP rules, example profile, demonstration guide, proposed study design.
- `synthetic_data/`: six authored evidence dossiers, with time bounds, counts and resource/lineage records.
- `evaluation/`: control and FIP prompts, answer key, scoring instructions.
- `templates/`: registration and assessment JSON, results CSV.
- `tools/`: local reproducibility check for synthetic cases and numerical examples; no model calls or network access.
- `sources/`: bibliography and source scope/versions.

## Reuse and citation

Cite the author, paper title, version and the exact repository release or archived DOI if assigned. See `CITATION.cff`. Repository: https://github.com/InlandSeas/PFOOM-Research. The paper designates the original publication tag `v3.0`. The corrected repository package is intended for tag `v3.0.1` (https://github.com/InlandSeas/PFOOM-Research/releases/tag/v3.0.1); cite this corrected tag once published. The manuscript and research protocol are unchanged. No DOI is assigned. Preserve prior versions and publish new releases rather than silently replacing evidence or scoring rules. Original research materials are CC BY 4.0; original Python code is MIT. See `LICENSE.md` and `LICENSE-code.txt`. No third-party paper PDFs or private development transcripts are included.

## Scientific scope and limitations

These are reference examples designed to exercise the rules. Real use requires independent task sampling, measurement validity, genuine evidence, adequate archive coverage and controlled assessor independence. Public examples may contaminate future evaluations; a new conversation is not proof of isolation. The protocol distinguishes a broad operational capability transition, its possible mechanism and an assessment of evidentiary access. A failure to establish occurrence is not proof of nonoccurrence. The paper invites researchers to investigate usability, reliability and empirical discriminative validity. A narrow capability increase can still create significant hazards. No probability estimate is implied.
