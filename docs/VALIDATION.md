# Validation and Delivery Evidence

Updated 2026-09-14. This public-safe summary describes implementation-side records from 2026-09-08. All operational cases are synthetic; no production source, raw model responses, runtime logs, or credentials are included. The full regression suite and evaluation harness are not shipped in this showcase, so these results cannot be reproduced by running this repository alone.

## Three Separate Questions

| Check | What a pass establishes | What it does not establish |
|---|---|---|
| Structure / traceability | Valid source ownership, quotations, IDs, projections, and AC / WP coverage | Correct interpretation of every source obligation |
| Semantic Gate v2 | Explicit source review preserves requirements, strength, conditions, boundaries, and roles | Correct executable implementation |
| Delivery execution | Generated utility satisfies the tested samples and required behavior | Reliability on arbitrary future requests |

Golden38 contains 38 annotated semantic items, including 26 required project requirements. It remains a stress case. The operational fixtures separately cover a single CSV cleanup, multi-CSV aggregation, and an existing API-to-CSV export. Their expected annotations and outputs are evaluation inputs, not model-generated proof of success.

## Operational Extraction Comparison

Luna and Terra each ran once per case at medium reasoning effort: six runs in total, without semantic repair or fallback. These are the model labels used in the recorded trials, not recommendations or a change to the default backend.

| Synthetic case | Luna medium | Terra medium |
|---|---|---|
| Low: single CSV cleanup | REJECT | PASS |
| Medium: multiple CSV aggregation | REJECT: schema violation | REJECT |
| High: existing API to CSV | REJECT | REJECT |

Five runs produced structurally valid contracts with passing provenance and 100% AC / WP coverage, but four of those still failed semantic review. Medium Luna did not produce a valid contract. This is why coverage alone is insufficient to approve an extraction.

The accepted low-complexity Terra contract contained 12 semantic items, including nine required items. It retained trimming, case-sensitive SKU deduplication, first-row retention, price strings, row order, input preservation, standard-library constraints, and delivery files. Optional deletion-count reporting remained optional. A single acceptance does not establish repeatable extraction quality.

## Fresh Extraction-to-Delivery Attempt

**Result: FAIL_AT_EXTRACTION.** A new Terra medium extraction for the low-complexity case declared a usage-example item without assigning an atomic source unit. Validation rejected it before saving a contract. The response was not repaired or retried; downstream implementation did not run on this failed output. Semantic quality and coverage were not reached for this attempt.

## Independent Delivery from an Accepted Contract

**Result: PASS within the tested scope.** To evaluate the downstream delivery step independently, the experiment explicitly reused the previously accepted contract for the same synthetic low-complexity case.

- Twelve items were retained across four projections, with all 48 entries traced to the source and all nine required items covered.
- A separate Codex implementation step produced a CSV cleanup script and a short usage file using Python 3.11's standard library.
- The implementation received canonical items and projections, without the sample or expected output. The generated code was not edited after generation.
- Execution evidence linked all nine required items to the implementation and its observed behavior.

| Execution case | Result |
|---|---|
| Supplied sample: six input rows, four retained rows | PASS |
| Quoting, commas, Unicode, and price-string representation | PASS |
| Maximum 500 rows with 250 retained SKUs | PASS |
| Header-only input | PASS |

All four checks confirmed CSV headers, cell strings, row order, and unchanged input. Output used CRLF while expected files used LF; semantic CSV comparisons passed, and byte comparisons passed after normalizing only line endings. Optional deletion-count reporting was not implemented and was not required for acceptance.

This downstream pass does not change the fresh end-to-end failure. Automated verification and delivery packaging remain outside the GUI product scope.

## Regression Evidence and Limits

The implementation-side run recorded **397 passing v1 / v2 tests**, with one existing FastAPI / Starlette dependency deprecation warning. The four delivery execution cases are separate and are not added to that pytest count. Regression tests use mocks and fixtures; they do not establish live-model extraction quality.

Protocol v3 adoption, model qualification, and delivery acceptance are separate decisions. No default model was changed by these trials. Further claims about unattended operation, larger cases, or repeatability require new evidence.
