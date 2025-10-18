import os
def run(params, context):
    user = params.get("user","unknown")
    token = os.getenv("OKTA_TOKEN")
    org = os.getenv("OKTA_ORG_URL")
    simulated = not (token and org)
    return {"status":"success","user":user,"simulated":simulated}
