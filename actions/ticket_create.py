def run(params, context):
    project = params.get("project","SOC")
    summary = params.get("summary","New ticket")
    key = f"{project}-{context.get('case_id','0001')}"
    return {"status":"created","ticket_key":key,"summary":summary,"simulated":True}
