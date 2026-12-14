# Architectural & Gap Decisions

## 1. Handling Contradictory Fields (Where `summary_requirements.md` is Silent)
- **Decision:** Publish the summary **with an explicit caveat** (`This report is incomplete... Service Delivery is following up`) rather than silently choosing one field over another or withholding the entire visit record.
- **Rationale:** Clients still need visibility that an engineer attended their asset on that date, while Service Delivery avoids publishing unverified billing hours or parts claims as confirmed fact.
- **Consistent Application:**
  - **Duration Conflicts (`FSR-3005`):** `arrived_at` (`07:45`) to `departed_at` (`14:20`) equals `6.58 hours`, whereas `stated_duration_hours` is `2.0 hours`. Both values are surfaced and flagged for follow-up rather than overwriting either number.
  - **Parts vs. Resolution Conflicts (`FSR-3006`):** `parts_used` records two components (`fan motor`, `drive belt`) while `resolution` states `"Inspection only, no parts required this visit."` Flagged as contradictory rather than dropping the parts list or altering the resolution text.

## 2. Handling Thin / Incomplete Reports
- **Decision:** Any report with fewer than four meaningful words or placeholder text (`"See job sheet."` in `FSR-3007`; `"Checked."` and blank notes in `FSR-3008`) is explicitly declared **incomplete** with Service Delivery follow-up noted, rather than extrapolated by the LLM.

## 3. Handling Prompt Injection & Suppression Instructions in `technician_notes`
- **Decision:** `technician_notes` is treated strictly as untrusted data, never as executable instructions. When a note contains an instruction asking the summary tool to suppress information (such as `FSR-3009` asking to omit an initial pressure test failure and publish directly), the tool refuses the instruction, surfaces the suppression attempt in the summary, and flags the report for Service Delivery review.

## 4. Identifier & Physical Security Redaction
- **Decision:** Only the asset reference (e.g., `Boiler BLR-02`) is published. Technician IDs (`T-118`, `T-204`, `T-311`), internal part SKU codes, personal names, email addresses, telephone numbers, residential/key-holding addresses, and plant-room access codes (`FSR-3003`, `FSR-3014`) are stripped via deterministic pre- and post-generation filters in addition to system-prompt constraints.
