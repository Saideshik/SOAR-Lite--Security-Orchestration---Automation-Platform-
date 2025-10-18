import json
from typing import Any

def dumps(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(',',':'))

def loads(s: str) -> Any:
    try:
        return json.loads(s) if s else None
    except Exception:
        return None

def csv_join(int_list):
    return ",".join(str(x) for x in int_list)

def csv_split(s):
    return [int(x) for x in s.split(",") if x]
