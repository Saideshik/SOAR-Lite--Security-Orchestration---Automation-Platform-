from flask import Blueprint, request, jsonify
from orchestrator.engine import process_alert

bp = Blueprint("splunk_ingest", __name__)

@bp.post("/ingest/splunk")
def ingest():
    data = request.json or {}
    alert = {
        "source": "splunk",
        "severity": data.get("result",{}).get("severity","medium"),
        "rule_name": data.get("search_name","splunk_rule"),
        "payload": data
    }
    alert_id = process_alert(alert)
    return jsonify({"ok": True, "alert_id": alert_id})
