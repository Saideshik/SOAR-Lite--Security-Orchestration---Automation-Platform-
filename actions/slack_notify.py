import os, requests
def run(params, context):
    text = params.get("text","(no text)")
    webhook = os.getenv("SLACK_WEBHOOK_URL")
    simulated = True
    if webhook:
        try:
            requests.post(webhook, json={"text": text}, timeout=5)
            simulated = False
        except Exception:
            simulated = True
    print("[SLACK]", text)
    return {"status":"sent","simulated":simulated}
