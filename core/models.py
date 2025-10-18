from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from core.db import Base

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True)
    source = Column(String(64))
    severity = Column(String(16))
    rule_name = Column(String(256))
    payload = Column(Text)  # JSON as text
    status = Column(String(32), default="new")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Case(Base):
    __tablename__ = "cases"
    id = Column(Integer, primary_key=True)
    title = Column(String(256))
    priority = Column(String(16))
    status = Column(String(32), default="open")
    alert_ids = Column(String(512))  # comma-separated ids
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ActionLog(Base):
    __tablename__ = "actions"
    id = Column(Integer, primary_key=True)
    case_id = Column(Integer)
    name = Column(String(128))
    params = Column(Text)  # JSON as text
    result = Column(Text)  # JSON as text
    status = Column(String(32))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Audit(Base):
    __tablename__ = "audits"
    id = Column(Integer, primary_key=True)
    entity = Column(String(64))
    entity_id = Column(Integer)
    event = Column(String(128))
    details = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
