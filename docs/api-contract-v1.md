# FileChecker report/API contract v1

This document describes the planned JSON report boundary. The report contract version is `1.0`, independent of the Python package version. `GET /health` is the only implemented endpoint in this task group. A future `POST /api/v1/reports` will accept one document and return this report; upload handling and analysis are not available yet. No submitted document is executed or opened in office software.

The authoritative JSON Schema is [report-v1.schema.json](contracts/report-v1.schema.json), generated from `filechecker.models.report.Report`. Model validation rejects unknown fields, invalid ranges, missing required finding data, dangling graph references, and a complete status with incomplete coverage.

## Report fields

| Field | Meaning |
| --- | --- |
| `contract_version` | Literal `1.0`; consumers should check it before parsing. |
| `id` | Report identifier. |
| `upload` | Original filename, extension, byte count, and SHA-256 digest; no file bytes. |
| `detected_format` | Content-derived format, or `null` if unknown. |
| `extension_matches` | Comparison with filename extension, or `null` if undecidable. |
| `status` | `complete`, `safety_not_confirmed`, or `unsupported`. `complete` means the modeled analysis coverage is complete, not that a document is safe. |
| `coverage` | `complete` flag and located items with state `analyzed`, `skipped`, `encrypted`, `damaged`, `unsupported`, or `limit_reached`. Significant uninspected content requires `complete: false`. |
| `findings` | Evidence-backed observations of possible behavior. |
| `graph` | Directed nodes and edges with finding/evidence references. |
| `risk` | Optional project risk index rationale, distinct from each finding's mechanism risk. May be `null` for incomplete analysis. |

Every finding has `id`, `family`, `format`, `mechanism`, `location`, `component`, `trigger`, `action`, `target`, `consequence`, `activation`, `risk`, `evidence`, `confidence`, and `coverage`. Nullable `trigger`, `action`, `target`, `consequence`, and mechanism `risk` mean the observation does not establish those facts. `visible_text` is separate from the actual `target`. Each evidence item has an ID, document/part location, description, and optional raw value. A location has `document_id`, `path`, and `locator`.

Activation is `interaction`, `refresh`, `automatic`, `conditional`, or `unknown`. Finding `risk` is mechanism risk from 0 to 4, or `null` when unknown; `confidence` is a separate 0–1 value. Neither proves execution or infection.

Graph nodes have types `document`, `part`, `component`, `event`, `action`, `external_target`, and `consequence`. A node may name a `parent_id` for embedded content. Edges have types `contains`, `triggers`, `performs`, `targets`, and `may_cause`; `conditional: true` means the relationship depends on interaction, viewer behavior, or another uncertain condition. Edge `evidence_ids` and node/edge `finding_ids` refer to entries in this report.

If present, `risk` has a 0–100 `index`, matching `band` (`minimal`, `low`, `elevated`, `high`, `critical`), `rule_version`, `partial`, and lists of contributions and bonuses. Each contribution names its opportunity, finding references, weight, activation factor, amount, and reason. A partial index retains `status: safety_not_confirmed`. The index describes potential harm, not infection probability or CVSS. Scoring rules and actual score computation belong to later task groups.

## Compatibility

`1.0` freezes field names and enum values for this initial contract. Additive fields or enum values require a documented compatible minor version; removal, type changes, or changed meanings require a new major version. Consumers should reject versions they do not support. The current model intentionally rejects unknown fields so producers cannot silently emit undocumented data.

