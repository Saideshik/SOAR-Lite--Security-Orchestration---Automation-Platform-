import os
def run(params, context):
    host = params.get("host","unknown")
    token = os.getenv("EDR_TOKEN")
    simulated = not bool(token)
    return {"status":"isolated","host":host,"simulated":simulated}
