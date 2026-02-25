# backend/api/routes_remediation.py

from fastapi import APIRouter
from discovery.tls_scanner import scan_tls
from discovery.cbom_generator import generate_cbom
from remediation.config_generator import generate_remediation

router = APIRouter()

@router.get("/remediation")
def remediation(domain: str):
    scan_data = scan_tls(domain)
    cbom = generate_cbom(scan_data)

    steps = generate_remediation(cbom)
    return {"remediation_steps": steps}