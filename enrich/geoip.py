def lookup(ip: str) -> dict:
    region = "RU" if ip.startswith("5.") else "US"
    return {"ip": ip, "country": region}
