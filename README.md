# AI-Assisted Workbench — Portfolio Showcase

> **Portfolio Showcase**
>
> The production implementation is private. All demo content in this repository is synthetic.

**Project status:** Working MVP / Portfolio Showcase

## Overview

Unstructured client requests often contain ambiguous scope, missing acceptance criteria, and hidden assumptions. AI-Assisted Workbench (AAW) converts those requests into a structured, human-reviewed delivery workflow.

The working MVP is a local-first browser application. AI proposes structured artifacts; a human reviews, edits, and explicitly confirms every decision-bearing stage.

This repository documents the product and its design. It is **not** the complete application source and cannot be cloned as the production AAW system.

## Workflow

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
- Ollama integration with no silent cloud fallback
- Structured LLM output validated with Pydantic
- One bounded repair attempt for invalid model output
- Explicit uncertainty labels: `EXPLICIT`, `ASSUMPTION`, `NEEDS_CONFIRMATION`, and `UNKNOWN`
- Human confirmation gates for Requirements, Scope, Acceptance Criteria, and Work Packet
- `SOURCE` / `AI_PROPOSED` / `USER_CONFIRMED` separation
- Dependency-aware `STALE` propagation
- Explicit in-scope, out-of-scope, and unknown classification
- SQLite persistence for resuming local cases

The MVP does not implement verification execution, delivery packaging, risk screening, job-fit scoring, proposals, or pricing.

## Architecture

```mermaid
flowchart TD
    User[User] --> GUI[Local Web GUI<br/>Jinja2 + HTML/CSS/JS]
    GUI --> API[FastAPI]
    API --> Workflow[Workflow Logic]
    Workflow --> DB[(SQLite)]
    Workflow --> LLM[Local Ollama]
    LLM --> Validation[Pydantic Validation]
    Validation --> Workflow
```

AAW deliberately uses a small monolithic architecture for a single-user local workflow. See [Architecture](docs/ARCHITECTURE.md) for the component boundary and dependency rules.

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

*The current MVP UI showing a synthetic, human-confirmed work packet. No real client data is shown.*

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
- Ollama and httpx
- pytest

## Repository Boundary

Included here:

- Product and architecture overview
- Synthetic end-to-end example
- Public-safe screenshot
- Simplified design snippet

Not included here:

- Production application source
- Runtime databases or logs
- Environment files, credentials, or client data
- Private sales, proposal, pricing, client-scoring, or risk-screening logic

This boundary is intentional: the repository demonstrates product design, local AI integration, state management, and human decision controls while keeping the operational system private.
