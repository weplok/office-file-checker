# Tasks

## 1. Project foundation and report contracts

- [x] 1.1 Create the Python package, dependency/lock configuration, formatting and lint configuration, and local Docker Compose skeleton; verify a clean environment can install the pinned dependencies and start the health endpoint.
- [x] 1.2 Define validated models for upload metadata, findings, evidence locations, coverage, graph nodes/edges, risk rationale, and report status; verify serialization round-trips representative complete and incomplete reports.
- [x] 1.3 Add the versioned report/API contract documentation and update the developer setup guide; verify every documented local setup command succeeds in a clean checkout.

## 2. Upload, isolation, and file identification

- [ ] 2.1 Implement single-file upload validation, generated temporary names, restrictive temporary storage, and guaranteed cleanup on success and failure; verify size/type rejection and cleanup paths with focused tests.
- [ ] 2.2 Implement parser worker limits for time, memory, expanded archive size, nesting, and object count, plus a no-network execution boundary; verify timeout/limit termination and outbound-network denial in the local deployment configuration.
- [ ] 2.3 Implement content-based identification for OLE2/CFB, OOXML/ZIP, ODF/ZIP, PDF, and RTF and compare the result with the extension; verify supported fixtures route to the expected family and mismatches are reported.
- [ ] 2.4 Add structural safety checks for unsafe archive paths, XML external entities, malformed containers, encryption, unsupported compression, cycles, and parser disagreement; verify unsafe paths/entities are not followed and incomplete coverage is emitted.
- [ ] 2.5 Document the upload and parser-isolation boundary and its configurable limits; verify deployment defaults and override behavior are documented.

## 3. Format-family parsers and embedded documents

- [ ] 3.1 Implement OLE2/CFB and RTF observations for VBA/auto-events, XLM, DDE/DDEAUTO, OLE objects/packages/links, templates, fields, hyperlinks, and embedded data; verify each supported observation includes evidence, location, activation, mechanism risk, confidence, and coverage.
- [ ] 3.2 Implement OOXML/ZIP observations for Word fields, Excel formulas/connections, presentation actions/media, external links, and embedded objects; verify external targets are recorded without network access and nested documents preserve parent links.
- [ ] 3.3 Implement ODF/ZIP observations for scripts/event bindings, external resources/data, formulas, embedded objects, and presentation actions; verify ordinary internal content is not misclassified as an external action.
- [ ] 3.4 Implement PDF observations for JavaScript, actions/chains, URI/Launch/form actions, attachments, file specs, rich media, object streams, encryption, and cyclic references; verify normal object streams/internal navigation are not risk findings by themselves.
- [ ] 3.5 Add representative benign, malformed, encrypted, and mechanism-specific fixtures with parser coverage documentation; verify each supported mechanism has a reproducible fixture or a documented limitation marked incomplete.

## 4. Finding normalization and recursive analysis

- [ ] 4.1 Normalize parser observations into the shared finding model, keeping visible link text separate from actual targets; verify model validation rejects missing evidence/location fields and preserves raw target values.
- [ ] 4.2 Implement bounded recursive analysis for supported embedded documents and stable parent-child identifiers; verify depth/object limits terminate cycles and retain a coverage explanation.
- [ ] 4.3 Implement structural anomaly and social-engineering observations with explicit heuristic/confidence labels and links to concrete targets where possible; verify pressure language without a linked action does not create a technical opportunity.
- [ ] 4.4 Document finding schema, activation states, mechanism risk meanings, and parser coverage; verify examples conform to the API models and do not claim observed execution.

## 5. Behavior graph and risk policy

- [ ] 5.1 Build directed behavior chains with typed nodes and `contains`, `triggers`, `performs`, `targets`, and `may_cause` edges; verify parent-child, conditional-edge, shared-target, and evidence references on representative reports.
- [ ] 5.2 Implement versioned JSON scoring rules, unique-opportunity deduplication, activation factors, and once-per-category bonuses; verify documented examples produce reproducible totals capped at 100.
- [ ] 5.3 Implement score bands, rationale output, and incomplete-analysis status precedence; verify significant uninspected content always yields “Safety not confirmed,” even when the partial score is low.
- [ ] 5.4 Document rule versioning, contribution rationale, mechanism-risk separation, and score limitations; verify the report states that the index is neither infection probability nor CVSS.

## 6. Web report and user experience

- [ ] 6.1 Implement the single-file web submission flow, progress/error states, and clear unsupported/oversized-file messages; verify users cannot mistake rejected input for an analyzed safe document.
- [ ] 6.2 Implement the result summary, coverage warning, finding list, and evidence/detail panel; verify complete and incomplete report fixtures show correct status, format, score, trigger, target, and uncertainty.
- [ ] 6.3 Implement the Cytoscape.js graph with node-type mapping, separate risk badges/borders, conditional edge styling, prioritization, and risk/action/activation filters; verify filtered graph and findings remain consistent.
- [ ] 6.4 Add accessible labels, legend, keyboard-operable controls, and plain-English static-analysis limitations; verify risk and node type remain understandable without color and the UI does not claim safety or execution.

## 7. End-to-end integration and local deployment

- [ ] 7.1 Connect upload, worker, format adapters, recursive analysis, findings, graph, scoring, API response, and browser report; verify one benign and one multi-mechanism fixture produce internally consistent JSON and UI output.
- [ ] 7.2 Add end-to-end checks for unsupported, malformed, encrypted, oversized, and limit-exceeding files; verify each returns a bounded response with correct coverage and no false “safe” status.
- [ ] 7.3 Finalize Docker Compose and operational documentation for local startup, configuration, logs without document contents, and temporary-file cleanup; verify the documented deployment starts and completes a sample analysis.
