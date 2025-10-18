# SOAR-Lite (Security Orchestration & Automation Platform)

A lightweight, demo-friendly SOAR platform built with **Python + Flask + SQLite** that:
- Ingests alerts (Splunk-style webhook or generic JSON)
- Runs **Sigma-like** correlation and simple enrichment
- Executes **Playbooks-as-Code** (YAML) with **Action Plugins**
- Stores alerts/cases/actions/audits in **SQLite**
- Offers minimal **Flask API** + HTML views (cases, playbooks, audits)
- Ships in **simulated mode** by default; real integrations enabled via environment variables

> This project is designed for internship/portfolio demos. It runs locally with no external services required.

---

## Features
- Alert ingestion: `/ingest/splunk` (POST) and `/ingest/generic` (POST)
- Correlation: toy Sigma evaluator over normalized event dicts
- Playbooks-as-code: YAML conditions/branches (e.g., phishing, brute-force)
- Enrichment: simulated VirusTotal/WHOIS/GeoIP modules
- Actions: Slack notify (simulated), Okta disable user (simulated), EDR isolate (simulated), ticket create (simulated)
- Persistence: SQLite database `soar.db`
- UI: simple lists for Cases and Audits

---

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export FLASK_APP=app.py
python app.py
```

Send a sample alert:
```bash
curl -X POST http://127.0.0.1:5000/ingest/splunk -H "Content-Type: application/json" -d '{
  "search_name":"phishing_subject_match",
  "result":{"user":"alice@corp.com","sender_domain":"bad.ru","src_ip":"5.6.7.8","severity":"high","subject":"urgent invoice overdue"}
}'
```

Expected server log: a simulated Slack message and an Okta disable action.

Open the minimal UI:
- Cases: http://127.0.0.1:5000/cases
- Audits: http://127.0.0.1:5000/audits
- Playbooks: http://127.0.0.1:5000/playbooks

---

## Project Layout

```
soar-lite/
  app.py
  config.py
  requirements.txt
  README.md
  core/
    db.py
    models.py
    utils.py
  ingest/
    splunk_webhook.py
    generic_webhook.py
  correlate/
    sigma_parser.py
  enrich/
    vt.py
    whois.py
    geoip.py
  playbooks/
    phishing.yml
    brute_force.yml
  rules/
    sigma/
      example_phishing.yml
      example_bruteforce.yml
  actions/
    __init__.py
    okta_disable.py
    slack_notify.py
    edr_isolate.py
    ticket_create.py
    email_notify.py
  orchestrator/
    engine.py
    dispatcher.py
  ui/
    routes.py
    templates/
      base.html
      cases.html
      audits.html
      playbooks.html
```

---

## Environment Variables (optional for real integrations)
- `SLACK_WEBHOOK_URL` – send real Slack notifications
- `OKTA_TOKEN` / `OKTA_ORG_URL` – call real Okta API (disabled by default)
- `EDR_TOKEN` – call your EDR vendor API (disabled by default)

By default, actions run in **simulated mode** (no network calls).

---

## Security Notes
- API is unsecured for demo simplicity; restrict access in real deployments.
- Use `.env` (with python-dotenv) and proper secret management in production.
- All actions are idempotent where possible; repeated actions won’t duplicate work for the same case+params.

---

## License
MIT
