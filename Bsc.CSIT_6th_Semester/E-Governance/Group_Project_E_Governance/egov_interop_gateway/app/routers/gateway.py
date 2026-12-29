from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from ..database import get_db
from ..models import VerificationRequest, AuditLedger, IRDTaxRecord
from ..schemas import ConsentActionSchema
from ..security import generate_audit_hash

router = APIRouter(prefix="/api/v1/gateway", tags=["GEA Gateway"])

@router.post("/consent/action")
def process_citizen_consent(payload: ConsentActionSchema, db: Session = Depends(get_db)):
    req = db.query(VerificationRequest).filter_by(request_id=payload.request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")

    action_status = "APPROVED" if payload.action.upper() == "APPROVE" else "REJECTED"
    req.status = action_status
    
    timestamp = datetime.utcnow()
    audit_hash = generate_audit_hash(
        requesting_agency=req.requesting_agency,
        providing_agency="Inland Revenue Department (IRD)",
        pan=req.target_pan,
        purpose=req.purpose,
        action=action_status,
        timestamp=timestamp
    )

    audit_entry = AuditLedger(
        timestamp=timestamp,
        requesting_agency=req.requesting_agency,
        providing_agency="Inland Revenue Department (IRD)",
        citizen_pan=req.target_pan,
        purpose=req.purpose,
        action=action_status,
        cryptographic_hash=audit_hash
    )
    db.add(audit_entry)
    db.commit()

    return {"status": "success", "request_id": req.request_id, "decision": action_status, "audit_hash": audit_hash}