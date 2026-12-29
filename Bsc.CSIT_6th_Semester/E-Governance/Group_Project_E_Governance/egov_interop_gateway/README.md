# Secure Cross-Agency Interoperability & Citizen-Consent Data Gateway (Nepal GEA)

A prototype implementation of a Government Enterprise Architecture (GEA)-compliant interoperability gateway designed for Nepal's e-governance ecosystem.

The system addresses the administrative gap where citizens are forced to repeatedly download, print, and submit physical documents (such as IRD Tax Clearance Certificates) to local government bodies (Wards/Municipalities), even though the data already exists digitally across government databases[cite: 1, 2].

---

## 🏛️ Academic Alignment (Nepal E-Governance Context)

* **Government Initiative:** Digital Nepal Framework, Nagarik App, and Government Enterprise Architecture (GEA)[cite: 1, 2].
* **Existing Gap / Challenge:** Inter-agency data silos, document tampering risks, duplicate submissions, and lack of citizen data sovereignty[cite: 1, 2].
* **Proposed Digital Innovation:** Tokenized, consent-driven inter-agency API gateway using Attribute-Based Access Control (ABAC)[cite: 1, 2].
* **E-Governance Concept:** Interoperability, Least Privilege, Non-Repudiation, and Citizen-Centric Governance[cite: 1, 2].
* **Expected Outcome:** Elimination of physical tax certificate verification, tamper-evident audit trails, and zero-knowledge attribute verification[cite: 1, 2].

---

## 📂 Project Directory Structure

```text
egov_interop_gateway/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # SQLite engine & session setup
│   ├── models.py            # Database tables (Citizens, IRD, Audit Logs, Requests)
│   ├── schemas.py           # Pydantic data validation schemas
│   ├── security.py          # Hashing, token generation & signatures
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── ird_provider.py  # Mock IRD tax record endpoints
│   │   ├── gateway.py       # Interoperability & Citizen Consent routing
│   │   └── municipality.py  # Ward/Municipality service requests
│   └── templates/           # Clean web UI for demonstration
│       ├── index.html       # Official landing hub with Nepal Gov branding
│       ├── citizen.html     # Citizen consent dashboard (Nagarik App mock)
│       └── municipality.html# Ward officer dashboard
├── demo.py                  # CLI automated end-to-end simulation script
├── requirements.txt         # Dependencies list
├── README.md                # Project documentation
└── run.py                   # Local startup script

## ⚙️ Core Architecture & Data Flow

* **Service Initiation (Municipality):** A municipal officer at **Ward No. 04** enters an applicant's **PAN** to process a business renewal[cite: 2].
* **Gateway Interception:** The **Interoperability Gateway** halts immediate data transmission and generates a **time-bound verification request**[cite: 2].
* **Citizen Consent (Nagarik App Mock):** The citizen logs into their dashboard, reviews the requesting entity, the purpose, and the specific attributes requested, and grants **cryptographic authorization**[cite: 2].
* **Scoped Attribute Fetch (IRD Provider):** The gateway queries the **Inland Revenue Department (IRD)** API and returns strictly the verified boolean status (`tax_compliant: true`), rather than exposing full financial records[cite: 2].
* **Tamper-Evident Audit Ledger:** Every cross-agency exchange is hashed (**SHA-256**) and logged with **timestamps**, **officer IDs**, and **statutory purpose** for accountability[cite: 2].

---

## 🚀 Setup & Execution (Quick Start)

### 1. Prerequisites
* **Python 3.10+** installed
* **VS Code** (recommended)

### 2. Environment Setup
Clone or open the project folder in **VS Code**, then execute in your terminal:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install required dependencies
pip install -r requirements.txt


### 3. Run the Application

Execute the startup script, which auto-creates **SQLite database tables** and seeds sample **IRD tax records**:

```bash
python run.py
Government Landing Portal: http://127.0.0.1:8000/

Municipality Officer Dashboard: http://127.0.0.1:8000/municipality

Citizen Consent Portal (Nagarik App): http://127.0.0.1:8000/citizen

Immutable Audit Ledger: http://127.0.0.1:8000/audit

Interactive OpenAPI/Swagger Docs: http://127.0.0.1:8000/docs

4. Viewing the SQLite Database in VS Code
To inspect the database tables (ird_tax_records, verification_requests, audit_ledger) visually:

Open Extensions: In VS Code, press Ctrl + Shift + X (or Cmd + Shift + X on macOS) to open the Extensions Marketplace.

Find Viewer: Search for SQLite Viewer (by Florian Klampfer) or Database Client (by cweijan).

Install: Click Install.

Inspect Database: In the file explorer, click on the generated egov.db file to view records, run queries, and track updates live.







