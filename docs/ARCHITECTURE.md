# Architecture Overview

## Purpose and Boundary

AI-Assisted Workbench is a single-user, local-first workflow application. Its purpose is to turn an unstructured request into decision-ready artifacts without allowing AI output to become approved scope automatically.

The production implementation is private. This document describes only the public-safe architecture and state model.

## v1 GUI Components

```mermaid
flowchart TD
    User[User] --> Browser[Local Browser GUI]
    Browser --> FastAPI[FastAPI Routes]
    FastAPI --> Workflow[Workflow Logic]
    Workflow --> SQLite[(SQLite)]
    Workflow --> Ollama[FreeToken / Ollama API]
    Ollama --> Structured[Structured JSON]
    Structured --> Pydantic[Pydantic Validation]
    Pydantic --> Workflow
```

| Component | Responsibility |
|---|---|
| Local Browser GUI | Intake, review, editing, status visibility, and explicit confirmation |
| FastAPI | Local HTTP routes and server-rendered pages |
| Workflow Logic | Generation eligibility, confirmation, and staleness rules |
| FreeToken / Ollama | Local structured draft generation; FreeToken is the default |
| Pydantic | Schema validation and rejection of malformed output |
| SQLite | Local persistence of source, AI proposal, and user version |

The architecture stays deliberately small: no agent framework, workflow engine, message queue, vector database, or cloud fallback is required for the MVP.

## Artifact Flow

```mermaid
flowchart LR
    Source[SOURCE<br/>Original request] --> Proposal[AI_PROPOSED<br/>Structured draft]
    Proposal --> Review{Human review}
    Review --> Confirmed[USER_CONFIRMED<br/>Approved content]
    Confirmed --> Downstream[Next artifact]
    Confirmed -->|Upstream content changes| Stale[STALE<br/>Review required]
```

The original request is immutable source material. AI output and human-edited content use separate storage fields so provenance remains visible.

## v1 Generation Safety

1. Only current, human-confirmed upstream artifacts are used for downstream generation.
2. The selected local backend returns structured output for validation.
3. Pydantic validates the response.
4. Invalid output receives at most one repair attempt.
5. Final failure leaves existing confirmed content unchanged and displays a short GUI error.

## STALE Propagation

| Confirmed artifact changed | Artifacts marked `STALE` |
|---|---|
| Requirements | Scope, Acceptance Criteria, Work Packet |
| Scope | Acceptance Criteria, Work Packet |
| Acceptance Criteria | Work Packet |

Draft-only edits do not propagate staleness. Reconfirming identical content also leaves downstream artifacts current.

## Independent Semantic Core v2

The core has no route or database integration with the v1 GUI. It does not replace v1 confirmation states or its `STALE` transitions.

1. Python partitions the raw request into atomic source units.
2. Extraction Protocol v3 asks the selected LLM once to classify items and assign every unit to an item or an allowed exclusion.
3. Python validates ownership and references, resolves quotations and offsets from the original source, and creates the canonical contract. Invalid responses fail without retries or semantic repair.
4. Requirements, Scope, Acceptance Criteria, and Work Packet are each projected directly from the saved contract, with no further LLM calls.
5. Validation checks all item IDs, contract revision, projection sections, verification obligations, and links from work packet entries to acceptance criteria.

Semantic IDs depend on the case ID and an explicit semantic key, rather than item wording or order. They are stable within the saved contract; a fresh model extraction is not guaranteed to choose the same keys. The content-bound contract revision detects mismatched projections.

Every projection retains every semantic item exactly once. Optional / preferred items are not mandatory obligations, conditional items retain their conditions, and unresolved required items remain unfulfilled. Required coverage measures traceability within the contract, not correctness of initial classification or successful execution.

The semantic quality gate additionally requires explicit human source review. A structurally valid contract can still fail because it strengthens a preference, weakens a requirement, or changes a boundary. See [validation results](VALIDATION.md).

## Delivery Experiment Boundary

The saved-contract delivery experiment passes canonical items and four projections to a separate Codex implementation step, then executes the generated utility against synthetic samples. This is experimental evaluation outside the application workflow. A fresh extraction failure and a successful delivery from a previously accepted contract are reported separately.

## Privacy Model

- The v1 application binds locally and defaults to FreeToken; Ollama can be explicitly selected.
- v2 can explicitly use Codex App Server with an existing login. That path sends request-derived source units to Codex and is not local-only.
- There is no silent cloud-LLM fallback.
- Runtime databases and environment files remain local and are not showcase assets.
- Client request bodies and generated artifacts are not written to normal application logs.
- This showcase contains only synthetic data and a conceptual code example.
