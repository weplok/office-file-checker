"""API v1 data shapes; these contain observations, not execution claims."""

from enum import StrEnum
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

NonEmpty = Annotated[str, Field(min_length=1)]
MechanismRisk = Annotated[int, Field(ge=0, le=4)]
ProjectRisk = Annotated[int, Field(ge=0, le=100)]
Confidence = Annotated[float, Field(ge=0, le=1)]


class ContractModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class UploadMetadata(ContractModel):
    filename: NonEmpty
    extension: str | None = None
    size_bytes: Annotated[int, Field(ge=0)]
    sha256: Annotated[str, Field(pattern=r"^[0-9a-f]{64}$")]


class EvidenceLocation(ContractModel):
    document_id: NonEmpty
    path: NonEmpty
    locator: NonEmpty


class Evidence(ContractModel):
    id: NonEmpty
    location: EvidenceLocation
    description: NonEmpty
    raw_value: str | None = None


class CoverageState(StrEnum):
    ANALYZED = "analyzed"
    SKIPPED = "skipped"
    ENCRYPTED = "encrypted"
    DAMAGED = "damaged"
    UNSUPPORTED = "unsupported"
    LIMIT_REACHED = "limit_reached"


class CoverageItem(ContractModel):
    id: NonEmpty
    location: EvidenceLocation
    state: CoverageState
    reason: NonEmpty
    significant: bool = True


class Coverage(ContractModel):
    complete: bool
    items: Annotated[list[CoverageItem], Field(min_length=1)]

    @model_validator(mode="after")
    def check_completeness(self) -> "Coverage":
        uninspected = any(
            item.significant and item.state != CoverageState.ANALYZED for item in self.items
        )
        if self.complete == uninspected:
            raise ValueError("complete must reflect significant uninspected content")
        return self


class Activation(StrEnum):
    INTERACTION = "interaction"
    REFRESH = "refresh"
    AUTOMATIC = "automatic"
    CONDITIONAL = "conditional"
    UNKNOWN = "unknown"


class Finding(ContractModel):
    id: NonEmpty
    family: NonEmpty
    format: NonEmpty
    mechanism: NonEmpty
    location: EvidenceLocation
    component: NonEmpty
    trigger: str | None
    action: str | None
    target: str | None
    visible_text: str | None = None
    consequence: str | None
    activation: Activation
    risk: MechanismRisk | None
    evidence: Annotated[list[Evidence], Field(min_length=1)]
    confidence: Confidence
    coverage: NonEmpty


class NodeType(StrEnum):
    DOCUMENT = "document"
    PART = "part"
    COMPONENT = "component"
    EVENT = "event"
    ACTION = "action"
    EXTERNAL_TARGET = "external_target"
    CONSEQUENCE = "consequence"


class GraphNode(ContractModel):
    id: NonEmpty
    type: NodeType
    label: NonEmpty
    risk: MechanismRisk | None = None
    finding_ids: list[NonEmpty] = Field(default_factory=list)
    parent_id: str | None = None


class EdgeType(StrEnum):
    CONTAINS = "contains"
    TRIGGERS = "triggers"
    PERFORMS = "performs"
    TARGETS = "targets"
    MAY_CAUSE = "may_cause"


class GraphEdge(ContractModel):
    id: NonEmpty
    source: NonEmpty
    target: NonEmpty
    type: EdgeType
    conditional: bool
    evidence_ids: list[NonEmpty] = Field(default_factory=list)
    finding_ids: list[NonEmpty] = Field(default_factory=list)


class Graph(ContractModel):
    nodes: list[GraphNode] = Field(default_factory=list)
    edges: list[GraphEdge] = Field(default_factory=list)


class RiskContribution(ContractModel):
    opportunity_id: NonEmpty
    finding_ids: Annotated[list[NonEmpty], Field(min_length=1)]
    reason: NonEmpty
    weight: Annotated[int, Field(ge=0)]
    activation_factor: Annotated[float, Field(ge=1, le=1.4)]
    amount: Annotated[float, Field(ge=0)]


class RiskBonus(ContractModel):
    category: NonEmpty
    reason: NonEmpty
    amount: Annotated[int, Field(ge=0)]
    finding_ids: Annotated[list[NonEmpty], Field(min_length=1)]


class RiskRationale(ContractModel):
    rule_version: NonEmpty
    index: ProjectRisk
    band: Literal["minimal", "low", "elevated", "high", "critical"]
    partial: bool
    contributions: list[RiskContribution] = Field(default_factory=list)
    bonuses: list[RiskBonus] = Field(default_factory=list)

    @model_validator(mode="after")
    def check_band(self) -> "RiskRationale":
        bands = ((9, "minimal"), (29, "low"), (59, "elevated"), (79, "high"), (100, "critical"))
        expected = next(name for maximum, name in bands if self.index <= maximum)
        if self.band != expected:
            raise ValueError(f"band must be {expected} for index {self.index}")
        return self


class ReportStatus(StrEnum):
    COMPLETE = "complete"
    SAFETY_NOT_CONFIRMED = "safety_not_confirmed"
    UNSUPPORTED = "unsupported"


class Report(ContractModel):
    contract_version: Literal["1.0"] = "1.0"
    id: NonEmpty
    upload: UploadMetadata
    detected_format: str | None
    extension_matches: bool | None
    status: ReportStatus
    coverage: Coverage
    findings: list[Finding] = Field(default_factory=list)
    graph: Graph = Field(default_factory=Graph)
    risk: RiskRationale | None = None

    @model_validator(mode="after")
    def check_report(self) -> "Report":
        if self.coverage.complete and self.status != ReportStatus.COMPLETE:
            raise ValueError("complete coverage requires complete status")
        if not self.coverage.complete and self.status == ReportStatus.COMPLETE:
            raise ValueError("incomplete coverage cannot have complete status")
        if self.status == ReportStatus.COMPLETE and self.risk is None:
            raise ValueError("complete reports require risk rationale")
        if self.risk is not None and self.risk.partial == self.coverage.complete:
            raise ValueError("risk.partial must reflect coverage completeness")
        finding_ids = {finding.id for finding in self.findings}
        evidence_ids = {evidence.id for finding in self.findings for evidence in finding.evidence}
        node_ids = {node.id for node in self.graph.nodes}
        edge_ids = {edge.id for edge in self.graph.edges}
        if len(node_ids) != len(self.graph.nodes) or len(finding_ids) != len(self.findings):
            raise ValueError("finding and node identifiers must be unique")
        if len(edge_ids) != len(self.graph.edges) or len(evidence_ids) != sum(
            len(finding.evidence) for finding in self.findings
        ):
            raise ValueError("edge and evidence identifiers must be unique")
        if any(
            edge.source not in node_ids or edge.target not in node_ids for edge in self.graph.edges
        ):
            raise ValueError("graph edges must reference existing nodes")
        if any(
            node.parent_id is not None and node.parent_id not in node_ids
            for node in self.graph.nodes
        ):
            raise ValueError("parent_id must reference an existing node")
        references = [ref for node in self.graph.nodes for ref in node.finding_ids]
        references += [ref for edge in self.graph.edges for ref in edge.finding_ids]
        if any(ref not in finding_ids for ref in references):
            raise ValueError("graph finding references must exist")
        if any(ref not in evidence_ids for edge in self.graph.edges for ref in edge.evidence_ids):
            raise ValueError("graph evidence references must exist")
        return self
