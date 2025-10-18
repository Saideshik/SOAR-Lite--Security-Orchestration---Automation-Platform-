def vt_reputation(ioc: str) -> dict:
    rep = "malicious" if (ioc.endswith(".ru") or ioc.startswith("5.")) else "clean"
    score = 85 if rep == "malicious" else 10
    return {"ioc": ioc, "rep": rep, "score": score}
