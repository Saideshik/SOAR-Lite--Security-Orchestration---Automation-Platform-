import yaml, fnmatch

def load_sigma(path: str):
    with open(path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def match_sigma(sigma_rule: dict, event: dict) -> bool:
    detection = sigma_rule.get("detection", {})
    for name, clause in detection.items():
        if name == "condition":
            continue
        for field, value in clause.items():
            ev_val = stringify(event.get(field, ""))
            if isinstance(value, str):
                if not fnmatch.fnmatch(ev_val, value):
                    return False
            elif isinstance(value, list):
                if not any(fnmatch.fnmatch(ev_val, v) for v in value):
                    return False
    return True

def stringify(v):
    return v if isinstance(v, str) else str(v)
