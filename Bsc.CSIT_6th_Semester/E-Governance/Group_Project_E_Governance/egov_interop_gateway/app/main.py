from fastapi import FastAPI, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from .database import get_db
from .models import VerificationRequest, AuditLedger, IRDTaxRecord
from .routers import ird_provider, gateway, municipality

app = FastAPI(title="Nepal GEA Interoperability Gateway")

templates = Jinja2Templates(directory="app/templates")

app.include_router(ird_provider.router)
app.include_router(gateway.router)
app.include_router(municipality.router)

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/municipality", response_class=HTMLResponse)
def municipality_page(request: Request, db: Session = Depends(get_db)):
    requests = db.query(VerificationRequest).all()
    return templates.TemplateResponse("municipality.html", {"request": request, "requests": requests})

@app.get("/citizen", response_class=HTMLResponse)
def citizen_page(request: Request, db: Session = Depends(get_db)):
    pending_requests = db.query(VerificationRequest).all()
    return templates.TemplateResponse("citizen.html", {"request": request, "requests": pending_requests})

@app.get("/audit", response_class=HTMLResponse)
def audit_page(request: Request, db: Session = Depends(get_db)):
    logs = db.query(AuditLedger).order_by(AuditLedger.timestamp.desc()).all()
    rows = "".join([
        f"""<tr>
            <td>{l.timestamp.strftime('%Y-%m-%d %H:%M:%S')}</td>
            <td><strong>{l.requesting_agency}</strong></td>
            <td>{l.providing_agency}</td>
            <td><code>{l.citizen_pan}</code></td>
            <td>{l.purpose}</td>
            <td><span style="font-weight:700; color:{'#15803d' if l.action=='APPROVED' else '#b91c1c'}">{l.action}</span></td>
            <td><code style="background:#f1f5f9; padding:2px 6px; border-radius:4px; font-size:0.75rem;">{l.cryptographic_hash[:20]}...</code></td>
        </tr>""" for l in logs
    ])
    
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>National Interoperability Audit Ledger | नेपाल सरकार</title>
        <link href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;700;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
        <style>
            body {{ font-family: 'Inter', sans-serif; background: #f8fafc; margin: 0; color: #334155; }}
            .strip {{ background: #C8102E; height: 4px; }}
            header {{ background: #fff; padding: 14px 2rem; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; }}
            .container {{ max-width: 1200px; margin: 24px auto; padding: 0 1.5rem; }}
            .card {{ background: #fff; border-radius: 10px; border: 1px solid #e2e8f0; padding: 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.03); }}
            table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; margin-top: 14px; }}
            th {{ background: #003893; color: #fff; padding: 12px; text-align: left; }}
            td {{ padding: 12px; border-bottom: 1px solid #f1f5f9; }}
            a {{ color: #003893; text-decoration: none; font-weight: 600; font-size: 0.85rem; }}
        </style>
    </head>
    <body>
        <div class="strip"></div>
        <header>
            <div>
                <h3 style="color:#C8102E; font-family:'Mukta'; margin:0;">नेपाल सरकार - राष्ट्रिय सूचना प्रविधि केन्द्र</h3>
                <h2 style="color:#003893; font-family:'Mukta'; margin:0;">अन्तर-निकाय डाटा विनिमय अभिलेख (Audit Ledger)</h2>
            </div>
            <a href="/">&larr; Return to Hub</a>
        </header>
        <div class="container">
            <div class="card">
                <h3>Cryptographically Signed Inter-Agency Exchange Logs</h3>
                <p style="font-size:0.85rem; color:#64748b;">All queries between public institutions are non-repudiable and timestamped in adherence with GEA standards.</p>
                <table>
                    <thead>
                        <tr>
                            <th>Timestamp</th>
                            <th>Consumer Agency</th>
                            <th>Provider Agency</th>
                            <th>PAN</th>
                            <th>Purpose</th>
                            <th>Status</th>
                            <th>SHA-256 Hash</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows if rows else "<tr><td colspan='7' style='text-align:center; padding:20px; color:#94a3b8;'>No audit records recorded yet. Initiate a verification request to generate logs.</td></tr>"}
                    </tbody>
                </table>
            </div>
        </div>
    </body>
    </html>
    """