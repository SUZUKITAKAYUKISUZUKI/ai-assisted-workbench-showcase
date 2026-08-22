# Architecture Overview

## Purpose and Boundary

AI-Assisted Workbench is a single-user, local-first workflow application. Its purpose is to turn an unstructured request into decision-ready artifacts without allowing AI output to become approved scope automatically.

The production implementation is private. This document describes only the public-safe architecture and state model.

## Components

```mermaid
flowchart TD
    User[User] --> Browser[Local Browser GUI]
    Browser --> FastAPI[FastAPI Routes]
    FastAPI --> Workflow[Workflow Logic]
    Workflow --> SQLite[(SQLite)]
    Workflow --> Ollama[Ollama API]
    Ollama --> Structured[Structured JSON]
    Structured --> Pydantic[Pydantic Validation]
    Pydantic --> Workflow
```

| Component | Responsibility |
|---|---|
| Local Browser GUI | Intake, review, editing, status visibility, and explicit confirmation |
| FastAPI | Local HTTP routes and server-rendered pages |
| Workflow Logic | Generation eligibility, confirmation, and staleness rules |
| Ollama | Local structured draft generation |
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

## Generation Safety

1. Only current, human-confirmed upstream artifacts are used for downstream generation.
2. Ollama returns schema-constrained structured output.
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

## Privacy Model

- The application binds locally and uses a locally hosted Ollama model.
- There is no silent cloud-LLM fallback.
- Runtime databases and environment files remain local and are not showcase assets.
- Client request bodies and generated artifacts are not written to normal application logs.
- This showcase contains only synthetic data and a conceptual code example.
