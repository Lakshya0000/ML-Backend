import json
import uuid
from datetime import datetime

def generate_stix_report(input_text, integrity_score, risk_index, viral_potential):
    """
    Generates a simplified STIX 2.1 JSON report.
    """
    report_id = f"report--{uuid.uuid4()}"
    indicator_id = f"indicator--{uuid.uuid4()}"
    
    stix_report = {
        "type": "bundle",
        "id": f"bundle--{uuid.uuid4()}",
        "objects": [
            {
                "type": "report",
                "id": report_id,
                "created": datetime.utcnow().isoformat() + "Z",
                "modified": datetime.utcnow().isoformat() + "Z",
                "name": "AI-Generated Content Detection Report",
                "description": f"Analysis of content with Integrity Score: {integrity_score} and Risk Index: {risk_index}",
                "published": datetime.utcnow().isoformat() + "Z",
                "object_refs": [indicator_id],
                "labels": ["threat-report", "ai-generated-content"]
            },
            {
                "type": "indicator",
                "id": indicator_id,
                "created": datetime.utcnow().isoformat() + "Z",
                "modified": datetime.utcnow().isoformat() + "Z",
                "name": "High Risk AI Content",
                "description": "Content detected as likely AI-generated with high viral potential.",
                "pattern": f"[file:content = '{input_text[:50]}...']", # Simplified pattern
                "pattern_type": "stix",
                "valid_from": datetime.utcnow().isoformat() + "Z",
                "labels": ["malicious-activity"],
                "confidence": int(integrity_score)
            }
        ]
    }
    
    return json.dumps(stix_report, indent=4)
