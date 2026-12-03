# Spec Delta

## Purpose

Defines a reproducible project risk index based on unique reachable document behavior chains, while preserving mechanism severity and analysis uncertainty as distinct values.

## ADDED Requirements

### Requirement: Separate mechanism risk from project index
The system SHALL represent mechanism risk on a 0–4 scale independently from the document project risk index on a 0–100 scale.

#### Scenario: Finding has a mechanism severity
- **WHEN** a finding is emitted
- **THEN** its mechanism risk SHALL be an integer from 0 to 4 or explicitly unknown, and SHALL NOT be presented as the project risk index

### Requirement: Score unique reachable opportunities
The system SHALL calculate the project risk index from unique reachable action opportunities rather than summing keywords or duplicate findings.

#### Scenario: Duplicate findings lead to the same opportunity
- **WHEN** multiple findings describe the same reachable action opportunity
- **THEN** that opportunity SHALL contribute to the index only once

#### Scenario: Event has no associated action
- **WHEN** an event is present without a reachable action
- **THEN** the event SHALL not receive the weight of an action

### Requirement: Apply documented weights and activation factors
The system SHALL calculate `R = min(100, Σ(wᵢ × kᵢ) + B)` using the project weights and activation factors: ordinary hyperlink 5, embedded document 10, external data source 15, hidden active content 20, macro/script 25, automatic action 35, external program launch 50; `k=1` for explicit interaction, `1.2` for refresh/recalculation, and `1.4` for automatic activation.

#### Scenario: Interaction-based opportunity
- **WHEN** an opportunity requires an explicit user click or confirmation
- **THEN** its contribution SHALL use `k=1`

#### Scenario: Refresh-based opportunity
- **WHEN** an opportunity can occur on refresh or recalculation
- **THEN** its contribution SHALL use `k=1.2`

#### Scenario: Automatic opportunity
- **WHEN** evidence establishes an automatic activation event
- **THEN** its contribution SHALL use `k=1.4`

#### Scenario: Activation is unknown
- **WHEN** the activation condition cannot be established
- **THEN** the system SHALL use `k=1`, lower confidence as appropriate, and disclose the uncertainty

### Requirement: Apply dangerous-chain and social-engineering bonuses once
The system SHALL apply at most one bonus per defined bonus category: 15 for a confirmed automatic-event-to-code-or-launch chain, 10 for an automatic/refresh event leading to a remote resource or data submission, and 5 for a social prompt linked to a specific risky chain.

#### Scenario: Multiple instances of one bonus category
- **WHEN** more than one chain qualifies for the same bonus category
- **THEN** the category bonus SHALL be applied only once to the document score

#### Scenario: Social prompt lacks a linked risky chain
- **WHEN** pressure language or a social indicator is not linked to a specific risky chain
- **THEN** it SHALL not receive the social-engineering bonus

### Requirement: Explain score bands and limitations
The system SHALL map scores to bands: 0–9 minimal, 10–29 low, 30–59 elevated, 60–79 high, and 80–100 critical, and SHALL retain rule version and score rationale in the report.

#### Scenario: Score is displayed
- **WHEN** a project risk index is shown
- **THEN** the report SHALL display its numeric value, band, contributing opportunities, activation factors, bonuses, and the applicable rule version

#### Scenario: Score interpretation is communicated
- **WHEN** the system explains the score
- **THEN** it SHALL state that the index represents potential harm and is neither infection probability nor CVSS

### Requirement: Incomplete analysis cannot be confirmed safe
The system SHALL set the final status to “Safety not confirmed” when significant content was not analyzed, regardless of the computed score for inspected content.

#### Scenario: Partial index exists
- **WHEN** analysis is incomplete but inspected content supports a score
- **THEN** the system MAY show that partial index with a clear coverage warning, and SHALL retain the final status “Safety not confirmed”

#### Scenario: Analysis is complete
- **WHEN** analysis completes without significant uninspected content
- **THEN** the system SHALL show the score and band without describing them as a probability of infection
