import re
from actions import REGISTRY

def render_param(value, context):
    if isinstance(value, str):
        def repl(m):
            path = m.group(1).split(".")
            cur = context
            for p in path:
                cur = cur.get(p, "")
            return str(cur)
        return re.sub(r"\{\{\s*([a-zA-Z0-9_\.]+)\s*\}\}", repl, value)
    return value

def run_actions(block, branch, context, audit_cb):
    actions = block.get("actions",{}).get(branch, [])
    for a in actions:
        name = a.get("action")
        params = {k: render_param(v, context) for k,v in (a.get("params",{})).items()}
        func = REGISTRY.get(name)
        if not func:
            res = {"error": f"unknown action {name}"}
        else:
            res = func(params, context)
        audit_cb("action", name, {"params": params, "result": res})
