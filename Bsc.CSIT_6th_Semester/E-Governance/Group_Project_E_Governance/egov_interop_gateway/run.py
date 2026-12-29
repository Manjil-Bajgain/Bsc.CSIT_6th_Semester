import uvicorn
from app.database import engine, Base, SessionLocal
from app.models import IRDTaxRecord

# Create tables
Base.metadata.create_all(bind=engine)

# Seed mock IRD data if empty
db = SessionLocal()
if not db.query(IRDTaxRecord).filter_by(pan="300123456").first():
    sample_taxpayer = IRDTaxRecord(
        pan="300123456",
        citizen_name="Aayush Sharma",
        fiscal_year="2082/83",
        is_cleared=True
    )
    db.add(sample_taxpayer)
    db.commit()
db.close()

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)