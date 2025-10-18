def run(params, context):
    to = params.get("to")
    template = params.get("template","generic")
    print(f"[EMAIL] to={to} template={template}")
    return {"status":"queued","to":to,"template":template,"simulated":True}
