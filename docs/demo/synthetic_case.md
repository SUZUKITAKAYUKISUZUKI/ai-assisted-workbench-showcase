# Synthetic Case: Local PDF-to-Markdown Utility

> This example is entirely fictional. It does not represent a real client, contract, or message.

## Original Request

A client needs a small Windows-local Python utility. The user selects a folder of text-based PDF files, and the utility uses a locally hosted Ollama model to create one Markdown file per PDF. Existing outputs must not be overwritten without a warning. Document content must not be sent to cloud services. OCR, user accounts, and scheduling are excluded. The exact Ollama model and maximum PDF size are not yet decided.

## Requirements

- **Goal:** Convert text-based PDFs into Markdown notes locally.
- **Deliverables:** A browser-based utility and a short setup guide.
- **Functional:** Select input/output folders, process PDFs, write one Markdown file per input, and warn before overwrite.
- **Constraint:** Windows-local execution using Ollama; no cloud upload.
- **UNKNOWN:** Exact Ollama model and maximum supported PDF size.

## Scope

**In scope**

- Local browser interface
- Text extraction from text-based PDFs
- Local Ollama processing
- Markdown output and overwrite warning
- Setup and run instructions

**Out of scope**

- OCR for scanned PDFs
- Cloud LLM providers
- User accounts
- Scheduled batch execution

**Unknown**

- Ollama model selection
- Maximum supported PDF size

## Acceptance Criteria

- The user can select input and output folders.
- Each supported PDF creates one Markdown file locally.
- Existing output is not overwritten without a clear warning.
- No document content is sent to a cloud service.
- The setup guide explains local installation and startup.

## Work Packet

**Objective:** Implement the confirmed local PDF-to-Markdown workflow and setup guide.

**Implementation tasks**

1. Implement folder selection and PDF discovery.
2. Extract text from supported PDFs.
3. Send extracted text to the configured local Ollama model.
4. Write Markdown output with overwrite protection.
5. Document setup and startup.

**Verification plan**

- Check one Markdown output is produced for each supported PDF.
- Check overwrite protection is shown for an existing filename.
- Check processing remains local.
- Follow the setup guide on a clean local environment.

**Open questions**

- Which Ollama model should be used?
- What maximum PDF size should be supported?
