# FileChecker Agent Instructions

## Project state and source of truth

- This repository is a greenfield project. Do not assume application code or runtime behavior exists until it is implemented.
- `FileChecker-specification.md` is the original product requirements source. Preserve it as supplied; write all new project artifacts in English.
- OpenSpec is the planning source of truth. Current product behavior belongs in `openspec/specs/`; proposed work belongs in `openspec/changes/<change>/`.
- The active MVP plan is `openspec/changes/deliver-filechecker-mvp/`.

## Product and safety boundaries

- FileChecker statically explains document capabilities and possible action chains. It is not a malware-signature scanner and must not claim absolute safety.
- Never execute, render through Office/LibreOffice, or otherwise open an uploaded document in an active office application.
- Never fetch URLs, resolve network paths, or make external connections as part of analysis.
- Treat files and archive members as hostile. Enforce upload, time, memory, decompression, nesting, and object-count limits; avoid unsafe archive extraction and XML external entities.
- Keep mechanism risk (0–4), confidence, and coverage distinct from the project risk index (0–100). An incomplete analysis must not be reported as confirmed safe.
- Findings describe potential behavior. Presence of a component alone does not prove execution.

## OpenSpec workflow

- Write specifications, plans, docs, comments, and user-facing strings in English.
- Use `openspec-propose` to prepare a change, `openspec-apply-change` only after the user asks to implement an approved plan, and verify/archive workflows as appropriate.
- Keep requirements observable and testable, with `SHALL` language and `WHEN`/`THEN` scenarios.
- Keep implementation choices in design documents, not behavioral requirements.
- Update the relevant OpenSpec specs when behavior changes; do not silently diverge from them.
- Do not mark a task complete without its stated verification evidence.

## Engineering expectations

- Prefer clear module boundaries by upload/API, file-family parser, normalized finding model, graph/risk engine, and web presentation.
- Keep parser dependencies and format coverage explicit; unsupported or undecodable content must be reflected in coverage.
- Do not introduce ML into the risk score without representative data and a separately reviewed specification change.
- Keep Android clients out of the web MVP unless separately approved.
