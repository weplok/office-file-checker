# Spec Delta

## Purpose

Defines how FileChecker accepts hostile office documents, identifies their actual formats, and analyzes them statically within explicit resource and coverage boundaries.

## ADDED Requirements

### Requirement: Supported document formats
The system SHALL accept DOC, DOCX, RTF, ODT, PDF, PPSX, PPTX, PPT, PPS, ODP, XLSX, XLS, and ODS documents for analysis.

#### Scenario: Supported document submitted
- **WHEN** a user submits a document whose content identifies as one of the supported formats
- **THEN** the system SHALL select the corresponding parser family and begin static analysis

#### Scenario: Unsupported or unrecognized document submitted
- **WHEN** the submitted content cannot be identified as a supported format
- **THEN** the system SHALL return a clear unsupported-format result and SHALL NOT claim the document is safe

### Requirement: Determine actual format from content
The system SHALL identify a document's actual type using signatures and internal structure, then report any mismatch with its filename extension.

#### Scenario: Extension disagrees with detected type
- **WHEN** the filename extension and detected content format differ
- **THEN** the report SHALL show both values and mark the ambiguity as a finding or coverage concern

#### Scenario: OOXML document contains VBA-related data
- **WHEN** VBA-related data is found in DOCX, XLSX, PPTX, or PPSX
- **THEN** the system SHALL attribute it to an embedded document, type disguise, or format anomaly where evidence supports that attribution, and SHALL NOT automatically claim that the outer OOXML file owns a native VBA project

### Requirement: Static and isolated analysis
The system SHALL analyze documents without executing them, opening them in office applications, or contacting any external resource referenced by their contents.

#### Scenario: Document references a remote resource
- **WHEN** a parser encounters a URL, remote template, network path, or external data connection
- **THEN** it SHALL record the reference as evidence without resolving or fetching it

#### Scenario: Document contains active content
- **WHEN** a parser encounters a macro, script, action, or embedded executable object
- **THEN** it SHALL inspect the content statically within configured limits and SHALL NOT execute it

### Requirement: Bounded parsing of hostile containers
The system SHALL enforce configurable limits for upload size, processing time, memory, expanded archive size, nesting depth, and parsed object count.

#### Scenario: Resource limit is reached
- **WHEN** processing reaches a configured limit
- **THEN** the system SHALL stop the affected analysis safely, record the limit and affected location, and mark coverage incomplete

#### Scenario: Archive contains unsafe paths or XML entities
- **WHEN** archive paths could escape an extraction root or XML contains external entity declarations
- **THEN** the system SHALL not write to the unsafe path or resolve external entities, and SHALL report the relevant structural concern

#### Scenario: Repeated or cyclic embedded object
- **WHEN** recursive analysis encounters a cycle or exceeds nesting/object limits
- **THEN** the system SHALL terminate that branch without hanging and SHALL preserve the parent-child relationship and incomplete coverage

### Requirement: Recursive embedded-document analysis
The system SHALL analyze supported embedded documents recursively within the same resource limits and preserve their relationship to the containing document.

#### Scenario: Supported embedded document found
- **WHEN** a supported document is extracted from an embedded object
- **THEN** the system SHALL analyze it as a child document and associate its findings with the parent component

#### Scenario: Embedded object is not a supported document
- **WHEN** an embedded object is not a supported analyzable document
- **THEN** the system SHALL identify its observed type when possible and report that its contents were not analyzed

### Requirement: Coverage and incomplete status
The system SHALL report which significant content was analyzed, skipped, encrypted, damaged, unsupported, or stopped by a limit.

#### Scenario: Encrypted or damaged content
- **WHEN** password protection, corruption, unsupported compression, or ambiguity prevents inspection of significant content
- **THEN** the report SHALL mark analysis incomplete and SHALL use the final status “Safety not confirmed”

#### Scenario: Complete analysis
- **WHEN** all supported content is parsed within limits
- **THEN** the report SHALL identify the analyzed formats and coverage while describing results as potential behavior rather than observed execution
