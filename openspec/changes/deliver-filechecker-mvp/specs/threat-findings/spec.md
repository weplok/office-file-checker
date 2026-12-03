# Spec Delta

## Purpose

Defines explainable findings for document mechanisms and social-engineering indicators, including evidence, activation context, confidence, and relationships between embedded content and possible actions.

## ADDED Requirements

### Requirement: Normalized evidence-backed finding
Each finding SHALL include `id`, `family`, `format`, `mechanism`, `location`, `component`, `trigger`, `action`, `target`, `consequence`, `activation`, `risk`, `evidence`, `confidence`, and `coverage`.

#### Scenario: Mechanism is found
- **WHEN** a parser identifies a supported mechanism
- **THEN** it SHALL emit a normalized finding with a source location, extracted evidence, activation state, mechanism risk from 0 to 4, confidence, and coverage

#### Scenario: Visible link text differs from target
- **WHEN** a link has visible text and a destination that differ
- **THEN** the finding SHALL preserve the visible text and actual destination as separate values

#### Scenario: Component has no established action
- **WHEN** a component is present but no action or activation path can be established
- **THEN** the finding SHALL distinguish its presence from an action and SHALL use an unknown or conditional activation as appropriate

### Requirement: Office mechanism coverage
The system SHALL inspect applicable Office documents and embedded Office documents for VBA and auto-events, XLM macro sheets, DDE/DDEAUTO, ActiveX, embedded and linked OLE, OLE packages, hyperlinks, external media, remote templates, external workbook links, database/web queries, UNC/SMB/WebDAV paths, local file links, and nonstandard URI schemes.

#### Scenario: Office active content has an entry point
- **WHEN** VBA, XLM, DDE, a macro action, or another active component has a discoverable entry point
- **THEN** findings SHALL represent the component, triggering event, possible action, target, and consequence as separate related facts

#### Scenario: Office document references external data
- **WHEN** the document contains an external workbook, query, OLE link, media resource, or database connection
- **THEN** the finding SHALL identify the external target and whether access is tied to opening, refreshing, recalculation, or explicit interaction

### Requirement: Word, Excel, and presentation mechanism coverage
The system SHALL inspect applicable Word and RTF fields, Excel formulas and data connections, and PowerPoint action settings and media links as specified by the product requirements.

#### Scenario: Word field references external content
- **WHEN** INCLUDETEXT, INCLUDEPICTURE, LINK, DDE/DDEAUTO, a linked template, or an auto-updating field is found
- **THEN** the finding SHALL identify the field, referenced target, and update condition

#### Scenario: Excel formula or connection has an external effect
- **WHEN** WEBSERVICE, HYPERLINK, IMAGE, DDE, external workbook links, Query Tables, ODBC/OLE DB, or XLM content is found
- **THEN** the system SHALL distinguish ordinary formulas from formulas or connections with a possible external or executable effect

#### Scenario: Presentation action is configured
- **WHEN** a slide or shape has a Run Program, Run Macro, hyperlink, mouse-over, mouse-click, or linked-media action
- **THEN** the finding SHALL associate the activation event with the configured action and target without assuming that it executed

### Requirement: PDF mechanism coverage
The system SHALL inspect PDF scripts, actions, forms, attachments, embedded files, rich media, file specifications, object streams, encryption, and cyclic references.

#### Scenario: PDF action chain is reachable
- **WHEN** OpenAction, AA, Next, page, annotation, form, bookmark, or another supported event references an action
- **THEN** the finding graph data SHALL preserve the event-to-action chain, including external targets or attachments where present

#### Scenario: PDF contains encrypted or unsupported objects
- **WHEN** encryption or an unsupported object prevents inspection
- **THEN** the system SHALL report the affected objects as uninspected and mark coverage incomplete

#### Scenario: Normal PDF structure is encountered
- **WHEN** the parser encounters ordinary object streams or internal navigation
- **THEN** it SHALL not assign risk solely because those structures exist

### Requirement: OpenDocument and RTF mechanism coverage
The system SHALL inspect ODF scripts and event bindings, external references, data sources, formulas with external effects, embedded objects, presentation actions, and RTF OLE objects, fields, DDE/DDEAUTO, templates, hyperlinks, and encoded object data.

#### Scenario: ODF script is bound to an event
- **WHEN** an ODF script is associated with an opening or user action event
- **THEN** the finding SHALL identify the event, script, possible action, and application-dependent conditions

#### Scenario: RTF contains encoded or embedded object data
- **WHEN** an RTF object or field contains encoded, linked, or embedded content
- **THEN** the system SHALL decode and inspect it within configured limits or report why inspection was incomplete

### Requirement: Structural anomaly findings
The system SHALL report structural conditions that affect interpretation or analysis coverage without treating every anomaly as proof of maliciousness.

#### Scenario: Container is malformed or ambiguous
- **WHEN** conflicting or malformed structures prevent reliable interpretation
- **THEN** findings SHALL describe the ambiguity and its coverage impact without asserting malicious execution

#### Scenario: Benign compression or internal structure
- **WHEN** normal ZIP compression, PDF object streams, or ordinary internal links are encountered
- **THEN** the system SHALL not report them as threats solely for being present

### Requirement: Social-engineering indicators
The system SHALL report supported social-engineering indicators separately from technical mechanisms and relate them to a specific link, attachment, or action when the document provides evidence for that relation.

#### Scenario: User is prompted to weaken protections or open a risky target
- **WHEN** document text urges macro enablement, protection disablement, attachment opening, or following a link
- **THEN** the system SHALL preserve the quoted or located evidence and link the indicator to the referenced target when determinable

#### Scenario: Address appears deceptive
- **WHEN** evidence indicates a displayed-link mismatch, lookalike or punycode domain, suspicious subdomain, deceptive attachment name, or QR-code destination
- **THEN** the system SHALL report the raw observed value and describe the indicator as heuristic where applicable

#### Scenario: Pressure language appears without a linked action
- **WHEN** urgency, authority, financial, or employment pressure is found without a specific related technical action
- **THEN** it SHALL be presented as context and SHALL NOT independently increase the technical risk index

#### Scenario: Same target has a technical and social finding
- **WHEN** a social-engineering indicator refers to a URL or attachment already represented by a technical finding
- **THEN** both findings SHALL be linked to the same target without creating duplicate technical opportunities
