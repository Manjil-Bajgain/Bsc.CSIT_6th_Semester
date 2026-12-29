from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import VerificationRequest, IRDTaxRecord
from ..schemas import TaxVerificationRequestSchema

router = APIRouter(prefix="/api/v1/municipality", tags=["Consumer: Municipality"])

@router.post("/request-verification")
def request_tax_verification(payload: TaxVerificationRequestSchema, db: Session = Depends(get_db)):
    """Initiated by Ward Officer. Halts for citizen authorization."""
    new_request = VerificationRequest(
        requesting_agency="Kathmandu Ward 04",
        target_pan=payload.pan,
        fiscal_year=payload.fiscal_year,
        purpose=payload.purpose,
        status="PENDING"
    )
    db.add(new_request)
    db.commit()
    db.refresh(new_request)

    return {
        "message": "Verification request created. Awaiting citizen authorization on Nagarik portal.",
        "request_id": new_request.request_id,
        "status": new_request.status
    }

@router.get("/check-status/{request_id}")
def check_verification_status(request_id: str, db: Session = Depends(get_db)):
    req = db.query(VerificationRequest).filter_by(request_id=request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")

    if req.status == "PENDING":
        return {"status": "PENDING", "message": "Awaiting citizen consent"}
    if req.status == "REJECTED":
        return {"status": "REJECTED", "message": "Citizen denied data access"}

    tax_record = db.query(IRDTaxRecord).filter_by(pan=req.target_pan, fiscal_year=req.fiscal_year).first()
    return {
        "status": "APPROVED",
        "tax_cleared": tax_record.is_cleared if tax_record else False,
        "citizen_name": tax_record.citizen_name if tax_record else "Unknown",
        "fiscal_year": req.fiscal_year
    }