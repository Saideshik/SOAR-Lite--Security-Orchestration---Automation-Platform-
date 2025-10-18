from flask import Blueprint, render_template
from core.db import SessionLocal
from core.models import Case, Audit
from core.utils import loads

bp = Blueprint("ui", __name__)

@bp.get("/cases")
def cases():
    db = SessionLocal()
    try:
        items = db.query(Case).order_by(Case.created_at.desc()).limit(100).all()
        return render_template("cases.html", items=items)
    finally:
        db.close()

@bp.get("/audits")
def audits():
    db = SessionLocal()
    try:
        items = db.query(Audit).order_by(Audit.created_at.desc()).limit(200).all()
        return render_template("audits.html", items=items, loads=loads)
    finally:
        db.close()

@bp.get("/playbooks")
def playbooks():
    import glob, yaml
    files = glob.glob("playbooks/*.yml")
    data = []
    for f in files:
        with open(f, "r", encoding="utf-8") as fh:
            data.append((f, yaml.safe_load(fh)))
    return render_template("playbooks.html", data=data)
