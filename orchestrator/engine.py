import glob, yaml
from core.db import SessionLocal, Base, engine
from core.models import Alert, Case, Audit
from core.utils import dumps, csv_join
from correlate.sigma_parser import load_sigma, match_sigma
from enrich.vt import vt_reputation
from enrich.whois import whois_domain
from enrich.geoip import lookup as geoip_lookup
from orchestrator.dispatcher import run_actions

Base.metadata.create_all(bind=engine)

SIGMA = [load_sigma(p) for p in glob.glob("rules/sigma/*.yml")]
PLAYBOOKS = [yaml.safe_load(open(p, "r", encoding="utf-8")) for p in glob.glob("playbooks/*.yml")]

def save_alert(db, data: dict) -> int:
    a = Alert(source=data.get("source"),
              severity=data.get("severity","medium"),
              rule_name=data.get("rule_name",""),
              payload=dumps(data.get("payload",{})))
    db.add(a); db.commit(); db.refresh(a)
    return a.id

def create_case(db, title: str, alert_ids):
    c = Case(title=title, priority="high", status="open", alert_ids=csv_join(alert_ids))
    db.add(c); db.commit(); db.refresh(c)
    return c.id

def add_audit(db, entity, entity_id, event, details):
    au = Audit(entity=entity, entity_id=entity_id, event=event, details=dumps(details))
    db.add(au); db.commit()

def normalize(alert_dict):
    payload = alert_dict.get("payload",{}).get("result", {}) if alert_dict.get("source")=="splunk" else alert_dict.get("payload",{})
    event = {
        "rule_name": alert_dict.get("rule_name",""),
        "severity": alert_dict.get("severity","medium"),
        "payload": {
            "user": payload.get("user") or payload.get("user_email"),
            "sender_domain": payload.get("sender_domain",""),
            "src_ip": payload.get("src_ip",""),
            "subject": payload.get("subject",""),
            "host": payload.get("host",""),
            "fail_count": payload.get("fail_count", 0),
        }
    }
    return event

def choose_playbook(event: dict):
    for pb in PLAYBOOKS:
        trig = pb.get("triggers",{})
        names = trig.get("match",{}).get("rule_name", [])
        rn = event.get("rule_name","")
        for pat in names:
            import fnmatch
            if fnmatch.fnmatch(rn, pat):
                return pb
    return None

def do_enrichment(event: dict):
    artifacts = {}
    src_ip = event["payload"].get("src_ip")
    domain = event["payload"].get("sender_domain")
    if src_ip:
        artifacts["ip"] = { "value": src_ip, **vt_reputation(src_ip), **geoip_lookup(src_ip) }
    if domain:
        artifacts["domain"] = { "value": domain, **vt_reputation(domain), **whois_domain(domain) }
    return artifacts

def evaluate_decision(step, event, artifacts):
    rule = step.get("decision",{}).get("when",{})
    any_rules = rule.get("any", [])
    for cond in any_rules:
        key = list(cond.keys())[0]
        val = cond[key]
        if key == "artifact.ip.rep == "malicious"":
            if artifacts.get("ip",{}).get("rep") == "malicious":
                return step.get("decision",{}).get("then","notify")
        elif key == "payload.fail_count >= 5":
            if int(event["payload"].get("fail_count",0)) >= 5:
                return step.get("decision",{}).get("then","observe")
        elif key == "payload.subject ~ "(?i)(urgent|invoice|overdue)"":
            import re
            subj = event["payload"].get("subject","")
            if re.search(r"(?i)(urgent|invoice|overdue)", subj):
                return step.get("decision",{}).get("then","escalate")
    return step.get("decision",{}).get("else","notify")

def process_alert(alert: dict) -> int:
    db = SessionLocal()
    try:
        alert_id = save_alert(db, alert)
        event = normalize(alert)
        sigma_hit = any(match_sigma(r, {**event, **event.get("payload",{})}) for r in SIGMA)
        title = f"Case for {event.get('rule_name') or 'generic-alert'}"
        case_id = create_case(db, title, [alert_id])

        def audit_cb(entity, name, details):
            add_audit(db, entity=name, entity_id=case_id, event="action", details=details)

        pb = choose_playbook(event)
        artifacts = do_enrichment(event)
        context = {"case_id": case_id, **event, "artifact": artifacts}

        if pb:
            for step in pb.get("steps", []):
                if "enrich" in step:
                    continue
                if "decision" in step:
                    branch = evaluate_decision(step, event, artifacts)
                    context["decision"] = branch
                if "actions" in step:
                    run_actions(step, context.get("decision","notify"), context, audit_cb)
            for post in pb.get("post", []):
                run_actions({"actions": {"post":[post]}}, "post", context, audit_cb)
        else:
            from actions import slack_notify
            res = slack_notify.run({"text":"Alert received without matching playbook."}, context)
            audit_cb("action","slack.notify",{"result":res})
        return alert_id
    finally:
        db.close()
