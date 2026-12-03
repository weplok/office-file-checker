import pytest
from pydantic import ValidationError

from filechecker.models.report import Report


def report_payload(*, complete: bool) -> dict:
    location = {"document_id": "doc-1", "path": "word/document.xml", "locator": "rId5"}
    finding = {
        "id": "finding-1",
        "family": "ooxml",
        "format": "docx",
        "mechanism": "external_hyperlink",
        "location": location,
        "component": "relationship rId5",
        "trigger": "click",
        "action": "open link",
        "target": "https://example.invalid/path",
        "visible_text": "View invoice",
        "consequence": "Viewer may open an external site",
        "activation": "interaction",
        "risk": 1,
        "evidence": [
            {
                "id": "evidence-1",
                "location": location,
                "description": "External relationship target",
                "raw_value": "https://example.invalid/path",
            }
        ],
        "confidence": 0.9,
        "coverage": "Relationship inspected",
    }
    items = [{"id": "coverage-1", "location": location, "state": "analyzed", "reason": "Parsed"}]
    if not complete:
        items.append(
            {
                "id": "coverage-2",
                "location": {"document_id": "doc-1", "path": "embedded.bin", "locator": "object 2"},
                "state": "encrypted",
                "reason": "Password required",
            }
        )
    return {
        "contract_version": "1.0",
        "id": "report-1",
        "upload": {
            "filename": "invoice.docx",
            "extension": ".docx",
            "size_bytes": 400,
            "sha256": "a" * 64,
        },
        "detected_format": "docx",
        "extension_matches": True,
        "status": "complete" if complete else "safety_not_confirmed",
        "coverage": {"complete": complete, "items": items},
        "findings": [finding],
        "graph": {
            "nodes": [
                {"id": "doc-1", "type": "document", "label": "invoice.docx"},
                {
                    "id": "action-1",
                    "type": "action",
                    "label": "Open link",
                    "risk": 1,
                    "finding_ids": ["finding-1"],
                    "parent_id": "doc-1",
                },
            ],
            "edges": [
                {
                    "id": "edge-1",
                    "source": "doc-1",
                    "target": "action-1",
                    "type": "performs",
                    "conditional": True,
                    "evidence_ids": ["evidence-1"],
                    "finding_ids": ["finding-1"],
                }
            ],
        },
        "risk": {
            "rule_version": "example-1",
            "index": 5,
            "band": "minimal",
            "partial": not complete,
            "contributions": [
                {
                    "opportunity_id": "link-1",
                    "finding_ids": ["finding-1"],
                    "reason": "User may open an external link",
                    "weight": 5,
                    "activation_factor": 1.0,
                    "amount": 5.0,
                }
            ],
            "bonuses": [],
        },
    }


@pytest.mark.parametrize("complete", [True, False])
def test_report_json_round_trip(complete: bool) -> None:
    report = Report.model_validate(report_payload(complete=complete))
    restored = Report.model_validate_json(report.model_dump_json())
    assert restored == report
    assert restored.findings[0].target == "https://example.invalid/path"
    assert restored.findings[0].visible_text == "View invoice"


def test_incomplete_report_cannot_claim_complete_status() -> None:
    payload = report_payload(complete=False)
    payload["status"] = "complete"
    with pytest.raises(ValidationError):
        Report.model_validate(payload)


def test_references_and_risk_are_validated() -> None:
    payload = report_payload(complete=True)
    payload["graph"]["edges"][0]["evidence_ids"] = ["missing"]
    with pytest.raises(ValidationError):
        Report.model_validate(payload)
    payload = report_payload(complete=True)
    payload["findings"][0]["risk"] = 5
    with pytest.raises(ValidationError):
        Report.model_validate(payload)
