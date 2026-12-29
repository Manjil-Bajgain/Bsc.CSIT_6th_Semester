from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TaxVerificationRequestSchema(BaseModel):
    pan: str
    fiscal_year: str
    purpose: str

class ConsentActionSchema(BaseModel):
    request_id: str
    action: str  # "APPROVE" or "REJECT"

class TaxStatusResponse(BaseModel):
    pan: str
    citizen_name: str
    fiscal_year: str
    is_cleared: bool
    verified_at: datetime