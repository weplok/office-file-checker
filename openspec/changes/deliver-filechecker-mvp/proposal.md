# Proposal

## Why

The repository currently contains a detailed product specification but no application or implementation plan. This change establishes the first FileChecker MVP as an implementable, security-conscious web service with explicit behavior contracts, architecture, and task groups.

## What Changes

- Define the upload and static-analysis pipeline for all 13 specified document extensions.
- Define normalized findings, format-specific mechanism coverage, recursive attachment analysis, and honest coverage reporting.
- Define the explainable 0–100 risk index and the graph/report experience.
- Establish the service architecture, safe parsing boundaries, deployment approach, and incremental implementation groups.
- Set up English-language project instructions and OpenSpec conventions.

## Capabilities

### New Capabilities
- `document-analysis`: Safe upload, format identification, static parsing, recursive attachment handling, and analysis coverage.
- `threat-findings`: Normalized, evidence-backed findings for document mechanisms and social-engineering indicators.
- `risk-assessment`: Reachable-chain scoring, mechanism severity, score bands, and incomplete-analysis status.
- `analysis-report`: JSON report and interactive graph of possible behavior chains.
- `web-interface`: Single-file submission and understandable result presentation.

### Modified Capabilities

None. This is the initial product capability set.

## Impact

- New Python/FastAPI backend, parser adapters, shared report models, risk/graph services, and HTML/CSS/JavaScript client.
- Candidate dependencies include Pydantic, `python-magic` or signature-based detection, `olefile`/`oletools`, `zipfile`, `defusedxml`, `odfpy`, `pikepdf`, NetworkX, Cytoscape.js, Jinja2, pytest, and Docker Compose. Final versions and exact library choices are to be checked during implementation.
- New project guidance in `AGENTS.md`, `openspec/config.yaml`, and `openspec/project.md`.
- The Russian `FileChecker-specification.md` remains the unchanged source of truth for detailed mechanism coverage.

## Out of Scope

- Malware signature scanning, sandbox execution, dynamic analysis, or guarantees that a document is safe.
- Fetching or reputation-checking external URLs.
- User accounts, persistence of uploaded documents, cloud deployment, and native Android application.
- Machine-learning classification that affects findings or scoring.
