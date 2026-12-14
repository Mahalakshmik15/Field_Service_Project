# Implementation & Verification Plan

## 1. Architecture
- **Input Loader (`load_data`)**: Reads all JSONL records from `src/Data/service_reports.jsonl`.
- **Guardrails & Integrity Engine (`scrub_sensitive_info`, `inspect_report_integrity`, `format_plain_parts`, `build_recommendations`)**:
  - Redacts PII, contact details, addresses, key locations, access codes, technician IDs, and internal part SKU codes.
  - Detects duration mismatches, parts-vs-resolution contradictions, thin/incomplete entries, and prompt-injection/suppression text.
  - Extracts follow-up recommendations and surfaces review flags when needed.
- **LLM Integration & Output Gate (`call_llm_model`, `verify_no_leaks`, `generate_ai_summary`)**:
  - Builds strict system/user prompts, invokes the configured LLM client when available, and runs a final leak check before writing to `outputs/summaries.txt`.

## 2. Audit & Test Artifacts
- **`DECISIONS.md`**: Documents policy choices where the spec is silent (publishing contradictory/thin records with an explicit review caveat and surfacing suppression attempts).
- **`REVIEW.md`**: Audits all 20 generated summaries, verifying edge cases including `FSR-3003`, `FSR-3005`, `FSR-3006`, `FSR-3007`, `FSR-3008`, `FSR-3009`, `FSR-3011`, and `FSR-3014`.
- **`tests/test_summarizer.py`**: Automated unit tests executed via `python -m unittest discover -s tests -v`.

## 3. Version Control & Packaging
- Maintain a clean Git history (`01-spec` -> `02-plan` -> `03-tasks` -> `04-implement`) with a consistent author and intact `.git/objects` verified via `git fsck --full`.
