# Spec Delta

## Purpose

Defines the machine-readable report and user-facing graph that explain detected document structure, possible action chains, risk, and analysis coverage.

## ADDED Requirements

### Requirement: Produce a complete report model
The system SHALL produce a report containing detected format, extension comparison, final status, analysis coverage, risk index when calculable, findings, and graph nodes and edges.

#### Scenario: Analysis report is returned
- **WHEN** analysis finishes or safely stops at a limit
- **THEN** the report SHALL include the result and coverage state for the inspected and uninspected content

#### Scenario: Report is serialized as JSON
- **WHEN** the report is requested through the service API
- **THEN** it SHALL be serializable as documented JSON with stable field names and references between findings and graph elements

### Requirement: Represent possible behavior as a directed graph
The system SHALL model behavior chains with document/part, component, event, action, external target, and consequence nodes, connected by `contains`, `triggers`, `performs`, `targets`, and `may_cause` edges.

#### Scenario: Finding has a possible action chain
- **WHEN** evidence supports a relationship between a document component and a possible consequence
- **THEN** the report SHALL provide the supported directed path and evidence references

#### Scenario: Relationship is conditional or application-dependent
- **WHEN** an edge depends on user interaction, viewer behavior, or an uncertain condition
- **THEN** the report SHALL mark the edge as conditional, such as with a dashed style in the visual graph

#### Scenario: Nested document is analyzed
- **WHEN** a finding originates from an embedded document
- **THEN** the graph SHALL show it as a child branch of its parent object

#### Scenario: Multiple findings share an external target
- **WHEN** findings resolve to the same normalized target
- **THEN** the graph MAY merge the target node while preserving each source relationship and evidence reference

### Requirement: Distinguish node type from risk level
The system SHALL encode node type and risk level separately and SHALL not rely on color alone to convey either value.

#### Scenario: Graph node is rendered
- **WHEN** a node is displayed
- **THEN** its type SHALL use a consistent label/color mapping and its risk SHALL use a separate border or badge with a visible legend

#### Scenario: Risk level is unknown
- **WHEN** a node has unknown risk
- **THEN** the display SHALL use an explicit unknown label and a distinct neutral style

### Requirement: Explain selected findings and paths
The system SHALL let the user inspect a finding or graph path to see its evidence, location, activation condition, application dependency, confidence, and concise explanation.

#### Scenario: User selects a finding or path
- **WHEN** a user selects a graph node, edge, or finding
- **THEN** the interface SHALL display the supporting evidence and relevant uncertainty without claiming the action occurred

### Requirement: Prioritize and filter graph content
The system SHALL initially emphasize the highest-risk paths and SHALL provide filters for risk level, action type, and activation category.

#### Scenario: User filters the graph
- **WHEN** the user applies one or more supported filters
- **THEN** the graph and finding list SHALL update consistently and SHALL preserve the relationship context of visible paths

#### Scenario: Graph is reduced to high-risk paths
- **WHEN** the report is first displayed
- **THEN** the graph SHALL prioritize the most consequential supported paths while keeping a discoverable way to inspect all findings
