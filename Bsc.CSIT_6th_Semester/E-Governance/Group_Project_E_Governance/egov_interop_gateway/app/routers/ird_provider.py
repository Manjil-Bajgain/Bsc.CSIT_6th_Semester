from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from ..database import get_db
from ..models import IRDTaxRecord
from ..schemas import TaxStatusResponse

router = APIRouter(prefix="/api/v1/ird", tags=["Provider: IRD"])

@router.get("/tax-compliance/{pan}", response_model=TaxStatusResponse)
def get_tax_compliance(pan: str, fiscal_year: str, db: Session = Depends(get_db)):
    """Authoritative endpoint hosted by Inland Revenue Department."""
    record = db.query(IRDTaxRecord).filter(
        IRDTaxRecord.pan == pan,
        IRDTaxRecord.fiscal_year == fiscal_year
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="No tax record found for the provided PAN and Fiscal Year")

    return TaxStatusResponse(
        pan=record.pan,
        citizen_name=record.citizen_name,
        fiscal_year=record.fiscal_year,
        is_cleared=record.is_cleared,
        verified_at=datetime.utcnow()
    )