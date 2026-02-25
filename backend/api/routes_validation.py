# backend/api/routes_validation.py

from fastapi import APIRouter
from remediation.config_generator import generate_remediation
from validation.oqs_validator import validate_config
from discovery.tls_scanner import scan_tls
from discovery.cbom_generator import generate_cbom

router = APIRouter()

@router.get("/validate")
def validate(domain: str):
    scan_data = scan_tls(domain)
    cbom = generate_cbom(scan_data)

    steps = generate_remediation(cbom)
    result = validate_config(steps)

    return {"certification_status": result}