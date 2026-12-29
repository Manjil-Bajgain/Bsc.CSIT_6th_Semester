import datetime
import uuid
from sqlalchemy import Column, String, Boolean, DateTime, Text
from .database import Base

class IRDTaxRecord(Base):
    """Authoritative tax data held at IRD."""
    __tablename__ = "ird_tax_records"

    pan = Column(String(20), primary_key=True, index=True)
    citizen_name = Column(String(100), nullable=False)
    fiscal_year = Column(String(20), nullable=False)
    is_cleared = Column(Boolean, default=False)
    issued_date = Column(DateTime, default=datetime.datetime.utcnow)

class VerificationRequest(Base):
    """Cross-agency request managed by the Gateway."""
    __tablename__ = "verification_requests"

    request_id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    requesting_agency = Column(String(100), default="Kathmandu Ward 04")
    target_pan = Column(String(20), nullable=False)
    fiscal_year = Column(String(20), nullable=False)
    purpose = Column(String(255), nullable=False)
    status = Column(String(20), default="PENDING")  # PENDING, APPROVED, REJECTED
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class AuditLedger(Base):
    """Immutable audit trail for every cross-agency transaction."""
    __tablename__ = "audit_ledger"

    log_id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    requesting_agency = Column(String(100), nullable=False)
    providing_agency = Column(String(100), default="Inland Revenue Department (IRD)")
    citizen_pan = Column(String(20), nullable=False)
    purpose = Column(String(255), nullable=False)
    action = Column(String(50), nullable=False)
    cryptographic_hash = Column(Text, nullable=False)