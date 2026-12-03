# Spec Delta

## Purpose

Defines the web workflow through which a user submits one document and understands the resulting format, coverage, potential risk, findings, and behavior graph.

## ADDED Requirements

### Requirement: Submit a single document without configuration choices
The web interface SHALL allow a user to submit one document for analysis without requiring the user to select its intended purpose or manually choose a parser.

#### Scenario: User submits a supported document
- **WHEN** a user selects or drops one supported document and starts analysis
- **THEN** the interface SHALL submit it for automatic content-based format detection and show analysis progress or completion

#### Scenario: User attempts to submit multiple documents
- **WHEN** the interface is configured for the MVP single-file flow and more than one file is selected
- **THEN** it SHALL clearly require a single file and SHALL not silently combine results

#### Scenario: Upload exceeds configured limit
- **WHEN** the selected file exceeds the service upload limit
- **THEN** the interface SHALL explain that the file cannot be accepted and SHALL not display a safety result

### Requirement: Present understandable analysis outcome
The result view SHALL display the detected format, analysis completeness, project risk index and band when available, findings, and interactive graph.

#### Scenario: Result is complete
- **WHEN** the analysis response is complete
- **THEN** the interface SHALL show the status, numeric score, band, and the most important findings with a way to inspect their evidence

#### Scenario: Result is incomplete
- **WHEN** the report indicates uninspected or unsupported content
- **THEN** the interface SHALL prominently show “Safety not confirmed” and identify the reason for incomplete coverage

#### Scenario: User reviews a potential action
- **WHEN** the user opens a finding detail
- **THEN** the interface SHALL explain what the file may do, what would trigger it, the target, and the uncertainty in plain English

### Requirement: Make visual risk cues accessible
The interface SHALL provide text labels and a legend for status, activation, node types, and risk levels, so color is never the sole carrier of meaning.

#### Scenario: User views risk or node styling
- **WHEN** risk and node types are shown through color or graph styling
- **THEN** the same distinctions SHALL be available through visible text, labels, or a legend

### Requirement: Clearly communicate product boundaries
The interface SHALL describe results as static analysis of potential behavior and SHALL not label a document definitively safe, infected, or observed executing based solely on these findings.

#### Scenario: User reads a final status
- **WHEN** the interface presents the analysis conclusion
- **THEN** it SHALL communicate the scope and limitations of the static analysis, including incomplete coverage where applicable
