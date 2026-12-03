# Design

## Context

The repository is greenfield; the only product input is `FileChecker-specification.md`. The proposed service accepts hostile files and must report potential behavior without executing documents or contacting referenced targets. See `proposal.md` for motivation and the capability specs for user-visible requirements.

## Goals / Non-Goals

**Goals:**

- Establish a modular Python web MVP that can analyze the specified format families and return an explainable JSON report.
- Make parsing bounded, isolated from external networks, and explicit about coverage and uncertainty.
- Keep format-specific extraction independent from normalized findings, graph construction, and scoring.
- Keep the browser presentation usable with both a graph and a textual findings view.

**Non-Goals:**

- Dynamic execution, Office automation, malware signatures, URL reputation lookups, or definitive safety verdicts.
- Persisting uploaded documents, user accounts, cloud deployment, or a native Android application.
- Machine-learning based scoring.

## Proposed Architecture

```text
Browser
  -> FastAPI upload/report API
    -> Upload validation and temporary workspace
      -> Content type detector
        -> Family parser adapters (OLE2, OOXML, ODF, PDF, RTF)
          -> Embedded-document coordinator (bounded recursion)
            -> Normalized findings + coverage
              -> Reachable-chain graph builder
              -> Deterministic risk scorer
                -> JSON report
                  -> Jinja2 page + Cytoscape.js graph and findings list
```

Suggested source boundaries are `api/`, `models/`, `detection/`, `parsers/` (one adapter per family), `analysis/` (embedded coordinator, graph, score), `rules/`, `templates/`, and `static/`. Keep these as logical boundaries; exact package layout can follow the repository's conventions when implementation starts.

## Decisions

### 1. One upload endpoint with asynchronous job semantics only if needed

Start with a single-file upload endpoint that returns a report directly while the expected processing time remains within request limits. Keep an internal analysis interface that can later be placed behind a job queue without changing parser contracts. A queue is deferred until measured latency requires it.

**Alternative considered:** Add a task broker and persistent job store from day one. Rejected for the MVP because it adds operational state and retention requirements before workload is known.

### 2. Content detection routes to family adapters

Use signature checks plus structural confirmation to select OLE2/CFB, OOXML/ZIP, ODF/ZIP, PDF, or RTF parsing. The adapter returns normalized observations and coverage events; it does not calculate the project score or render UI data. Treat library suggestions in the source specification as candidates and evaluate parser limitations/security before pinning versions.

**Alternative considered:** One monolithic parser with extension-based routing. Rejected because extensions are untrusted hints and family formats have different structures and failure modes.

### 3. Shared normalized report model

Use Pydantic models at API boundaries for findings, evidence locations, coverage, graph nodes/edges, score rationale, and final status. Preserve raw evidence values needed for explanation, but avoid placing entire document contents in logs or routine responses. Attachments receive stable parent-child identifiers.

**Alternative considered:** Let each parser emit arbitrary JSON. Rejected because it weakens validation and makes consistent scoring, rendering, and compatibility difficult.

### 4. Static parsing in a restricted worker boundary

Run parsers without network egress and with explicit CPU/time, memory, expanded-size, nesting, and object-count limits. The MVP may use a subprocess per analysis to make timeouts and crashes containable; enforce filesystem permissions and clean temporary storage after completion. Never extract archive entries by trusting their paths. Disable external XML entity resolution. Do not rely on application-level checks alone for network denial.

**Alternative considered:** Parse directly in the web request process. Rejected because hostile inputs and native parser crashes could affect API availability and isolation.

### 5. Separate risk policy from extraction

Store the scoring weights, activation factors, bonuses, bands, and rule version in reviewed JSON rule data. Deduplicate by stable reachable opportunity identity before scoring. The graph builder and scorer consume the same normalized chain model so score explanations map to visible evidence.

**Alternative considered:** Put risk weights inside individual parsers. Rejected because it duplicates policy and can make equivalent mechanisms score inconsistently.

### 6. API and browser use one report contract

Return a versioned JSON report. Render the initial web page with Jinja2 and Cytoscape.js, while keeping a textual finding list and details panel as first-class views. Use neutral labels and accessible text so color is supplementary. Do not expose implementation-library names to end users.

**Alternative considered:** Build a separate SPA and duplicate client/server schemas. Deferred because a server-rendered MVP reduces moving parts and can still render the graph interactively.

### 7. Ephemeral file handling by default

Use a unique temporary workspace per request, restrictive permissions, generated storage names, and guaranteed cleanup on success, error, and timeout. Keep reports free of persistent document bytes. If future product needs require retention, specify consent, deletion, and access controls in a separate change.

**Alternative considered:** Keep uploads for result history. Rejected for the MVP due to unnecessary sensitivity and retention risk.

## Risks / Trade-offs

- [Parser library misses or misinterprets a format feature] → Report parser/version coverage, keep fixtures for supported mechanisms, and mark unsupported structures incomplete rather than safe.
- [Resource limits stop analysis of a legitimate large file] → Make limits configurable, return the exact limit/coverage reason, and never silently downgrade the result.
- [Family parsers disagree on detected type] → Preserve conflicting observations and surface ambiguity; do not force a confident single type.
- [Score weights may be perceived as calibrated security probability] → Version the policy and show contribution rationale and the explicit non-probabilistic disclaimer.
- [Parser subprocess still has a large attack surface] → Deny network egress, restrict filesystem/process privileges, keep dependencies patched, and limit resources at the operating-system/container boundary.
- [Graph can become visually dense] → Collapse by default to important paths, keep all findings in an accessible list, and provide risk/action/activation filters.

## Migration Plan

There is no deployed system or existing user data to migrate. Implement the API/report contract first, then parser families, chain/scoring logic, and the browser interface. Local Docker Compose should provide the initial repeatable deployment. Rollback consists of reverting the application image/source; the MVP has no persistent user data or schema migration.

## Open Questions

- Exact upload and expanded-archive limits require deployment target measurements; begin with conservative configuration and document defaults.
- Exact library versions and licenses require dependency review during implementation.
- Whether analysis needs a background queue depends on measured end-to-end latency and target hosting constraints.
