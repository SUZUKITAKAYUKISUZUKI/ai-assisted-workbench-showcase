# AI-Assisted Workbench — Portfolio Showcase

> **Portfolio Showcase**
>
> The production implementation is private. All demo content in this repository is synthetic.

**Project status:** Working local GUI + independent Semantic Core v2 / Portfolio Showcase

**Updated:** 2026-09-14. Evaluation results below refer to recorded runs on 2026-09-08.

## Overview

Unstructured client requests often contain ambiguous scope, missing acceptance criteria, and hidden assumptions. AI-Assisted Workbench (AAW) converts those requests into a structured, human-reviewed delivery workflow.

The working MVP is a local-first browser application. AI proposes structured artifacts; a human reviews, edits, and explicitly confirms every decision-bearing stage.

An independent **Semantic Core v2** now extracts a canonical case contract once, then projects Requirements, Scope, Acceptance Criteria, and Work Packet without further LLM calls. Stable IDs and source quotations make every projected item traceable. This core is available through Python API / CLI in the implementation; it is not yet integrated into the GUI or its database.

This repository documents the product and its design. It is **not** the complete application source and cannot be cloned as the production AAW system.

## Current Capabilities

| Area | Implemented / observed | Boundary |
|---|---|---|
| v1 local GUI | Human review, confirmation, downstream staleness, work packet export | Existing browser workflow |
| Semantic Core v2 | One canonical contract, four direct projections, source trace and coverage validation | Independent API / CLI; no GUI integration |
| Extraction Protocol v3 | One LLM extraction over atomic source units; deterministic source ownership checks | No retry, semantic repair, or fallback |
| Semantic evaluation | Golden38 stress case and three synthetic operational cases | Human source review plus structural checks |
| Delivery experiment | CSV utility passed four execution cases from a previously accepted contract | Fresh extraction-to-delivery run failed at extraction |

## v1 GUI Workflow

```text
Client Request (SOURCE)
        ↓
Requirements (AI proposal → human confirmation)
        ↓
Scope (AI proposal → human confirmation)
        ↓
Acceptance Criteria (AI proposal → human confirmation)
        ↓
Work Packet (AI proposal → human confirmation)
```

Each confirmation gate is explicit. AI output never becomes an approved project decision automatically.

## Why Human-in-the-loop

- **AI proposes; a human decides.** Generated artifacts begin as `AI_PROPOSED`.
- **Missing facts remain visible.** Unknown information is marked `UNKNOWN`, not silently invented.
- **Scope stays controlled.** The model cannot independently approve deliverables or scope.
- **Changes remain traceable.** Original source, AI proposals, and human-confirmed content are stored separately.
- **Downstream work cannot look current when it is not.** A confirmed upstream change marks dependent artifacts `STALE`.

## Key Features

- Local-first, Japanese-language browser GUI
- FreeToken CLI as the default local backend; Ollama available by explicit selection
- No silent cloud fallback
- Structured LLM output validated with Pydantic
- One bounded repair attempt for invalid model output in the v1 GUI
- Explicit uncertainty labels: `EXPLICIT`, `ASSUMPTION`, `NEEDS_CONFIRMATION`, and `UNKNOWN`
- Human confirmation gates for Requirements, Scope, Acceptance Criteria, and Work Packet
- `SOURCE` / `AI_PROPOSED` / `USER_CONFIRMED` separation
- Dependency-aware `STALE` propagation
- Explicit in-scope, out-of-scope, and unknown classification
- SQLite persistence for resuming local cases

The GUI does not implement verification execution, delivery packaging, risk screening, job-fit scoring, proposals, or pricing. The separate delivery experiment below does not add those product features.

## Architecture

```mermaid
flowchart TD
    User[User] --> GUI[Local Web GUI<br/>Jinja2 + HTML/CSS/JS]
    GUI --> API[FastAPI]
    API --> Workflow[Workflow Logic]
    Workflow --> DB[(SQLite)]
    Workflow --> LLM[Local FreeToken / Ollama]
    LLM --> Validation[Pydantic Validation]
    Validation --> Workflow
```

AAW deliberately uses a small monolithic architecture for a single-user local workflow. See [Architecture](docs/ARCHITECTURE.md) for the component boundary and dependency rules.

## Semantic Core v2

```mermaid
flowchart TD
    Raw[Original request] --> Units[Python: atomic source units]
    Units --> Extract[LLM: one extraction]
    Extract --> Validate[Validate structure and source ownership]
    Validate --> Contract[Canonical Case Contract]
    Contract --> Requirements[Requirements]
    Contract --> Scope[Scope]
    Contract --> AC[Acceptance Criteria]
    Contract --> WP[Work Packet]
    Requirements --> Check[Validate IDs, source trace, AC links and coverage]
    Scope --> Check
    AC --> Check
    WP --> Check
```

The four projections use **zero LLM calls**. Optional, preferred, conditional, and undecided items retain their meaning instead of automatically becoming required work. Each source unit must belong to an item or have an allowed exclusion reason; missing ownership and invalid references fail validation.

Coverage of 100% means that the contract's required IDs reach their verification obligations. It does **not** prove that the original extraction preserved every requirement or that a delivered program works. Gate v2 combines structural validation with explicit human review against the source.

## Evaluation Snapshot

Recorded on 2026-09-08; these are bounded experiments, not a general success-rate estimate.

| Experiment | Result |
|---|---|
| Three synthetic cases × Luna / Terra, medium, one run each | Only low-complexity Terra passed the semantic gate; five runs were rejected |
| Previously accepted CSV contract → implementation | PASS: all nine required items traced to implementation / execution evidence |
| Generated CSV utility | PASS: supplied sample plus Unicode / quoting / price representation, 500 rows, and header-only input |
| Fresh request → extraction → delivery | FAIL_AT_EXTRACTION: an item had no source-unit assignment; downstream stages did not run on that output |
| v1 / v2 regression suite | 397 tests passed in the recorded run; one existing dependency deprecation warning |

The successful delivery experiment explicitly reused a previously accepted contract. It does not cancel the fresh extraction failure or demonstrate reliable unattended delivery. Default model settings were not changed on the strength of these trials.

See [Validation and Delivery Evidence](docs/VALIDATION.md) for the case matrix, test boundaries, and limitations.

## State Model

```mermaid
stateDiagram-v2
    [*] --> AI_PROPOSED: AI generates a draft
    AI_PROPOSED --> USER_CONFIRMED: Human reviews and confirms
    USER_CONFIRMED --> STALE: Confirmed upstream content changes
    STALE --> AI_PROPOSED: Regenerate or edit
    STALE --> USER_CONFIRMED: Human reviews and reconfirms
```

The source request is preserved separately as `SOURCE`. `STALE` content remains visible, but is not treated as current input for downstream generation.

## Screenshot

![AAW work packet workspace with a five-stage progress rail and synthetic case data](assets/workspace.png)

*The v1 GUI screenshot captured for the original showcase, showing a synthetic, human-confirmed work packet. No real client data is shown.*

## Synthetic Demo

The included [synthetic PDF-to-Markdown case](docs/demo/synthetic_case.md) follows one fictional request through Requirements, Scope, Acceptance Criteria, and Work Packet. It illustrates uncertainty handling, explicit exclusions, and confirmation gates without using client material.

## Public-safe Design Example

[human_in_the_loop_example.py](snippets/human_in_the_loop_example.py) is a small conceptual example of confirmation and downstream staleness. It is intentionally simplified and is not copied production source.

## Technology Stack

- Python 3.11+
- FastAPI and Uvicorn
- Jinja2, HTML, CSS, and minimal Vanilla JavaScript
- SQLAlchemy and SQLite
- Pydantic
- FreeToken CLI / Ollama and httpx
- Optional Codex App Server backend for explicitly selected v2 extraction trials
- pytest

## Local and Cloud Boundaries

The v1 default uses a locally hosted FreeToken model (`Ornith-1.5-35B-A3B-NVFP4`); Ollama remains an explicit alternative. In v2, selecting the optional Codex App Server backend sends source units derived from the request to Codex using an existing login. This is an explicit external backend choice, not a silent fallback or an entirely local execution path.

## Repository Boundary

Included here:

- Product and architecture overview
- Synthetic workflow example
- Semantic Core architecture and summarized evaluation results
- Public-safe screenshot
- Simplified design snippet

Not included here:

- Production application source
- Runtime databases or logs
- Environment files, credentials, or client data
- Private sales, proposal, pricing, client-scoring, or risk-screening logic

This boundary is intentional: the repository demonstrates product design, local AI integration, state management, and human decision controls while keeping the operational system private.
