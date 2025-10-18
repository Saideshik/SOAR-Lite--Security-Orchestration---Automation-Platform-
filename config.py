import os

DB_URL = os.getenv("SOAR_DB_URL", "sqlite:///soar.db")
SECRET_KEY = os.getenv("SOAR_SECRET_KEY", "dev-secret")
SIMULATED = os.getenv("SOAR_SIMULATED", "true").lower() in ("1","true","yes")
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")
OKTA_TOKEN = os.getenv("OKTA_TOKEN")
OKTA_ORG_URL = os.getenv("OKTA_ORG_URL")
EDR_TOKEN = os.getenv("EDR_TOKEN")
