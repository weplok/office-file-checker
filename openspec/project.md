# FileChecker Project Context

## Product

FileChecker is a static document-analysis web service. A user submits one office document and receives the detected format, analysis coverage, a project risk index, explainable findings, and an interactive graph of possible behavior chains. It reports capabilities encoded in a document; it does not claim that a capability executed or that the file is definitively safe or malicious.

## Repository state

The repository is greenfield. The only product input at setup time is `FileChecker-specification.md`, written in Russian. The MVP scope is its web-service flow and listed document formats. Android is an optional future client, not part of this MVP.

## Supported formats and parser families

- OLE2/CFB: DOC, XLS, PPT, PPS
- OOXML/ZIP: DOCX, XLSX, PPTX, PPSX
- ODF/ZIP: ODT, ODS, ODP
- PDF
- RTF

The intended MVP covers all mechanisms and structural checks in the source specification. A finding uses a normalized model with identity, family, format, mechanism, location, component, trigger, action, target, consequence, activation, mechanism risk (0–4), evidence, confidence, and coverage.

## Security and privacy constraints

- Parsing is static. Never launch documents or office applications.
- Never fetch external URLs or network paths during analysis.
- Bound input size, processing time, memory, expanded archive size, nesting depth, and object count.
- Do not extract archive entries to paths supplied by the file.
- Disable external XML entities and avoid archive path traversal.
- Delete temporary uploads after processing; do not retain document contents in reports or logs beyond what is required for evidence.
- Report encrypted, damaged, unsupported, or otherwise uninspected content as incomplete coverage. Incomplete analysis cannot yield a “confirmed safe” status.

## Risk model

Mechanism severity (0–4) and the project risk index (0–100) are separate measures. The index is based on unique reachable action chains, activation context, and bounded bonuses for defined dangerous combinations. It is not a probability of infection and not CVSS. Keep rule version and score rationale in the report.

## Intended stack

The source proposes Python, FastAPI, Pydantic, format-specific parsing libraries, NetworkX, Cytoscape.js, Jinja2, JSON rules, pytest, and Docker Compose. Treat these as candidate tools and confirm compatibility/security during implementation. The API and report model should remain independent of the web client.

## Language

All new project artifacts and product-facing UI copy are in English. Keep the original Russian requirements document unchanged as the source reference unless the user requests its translation.
