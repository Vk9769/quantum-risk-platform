from fastapi import APIRouter
from discovery.tls_scanner import scan_tls
from discovery.cbom_generator import generate_cbom

router = APIRouter()

@router.get("/scan")
def scan(domain: str):
    scan_data = scan_tls(domain)
    cbom = generate_cbom(scan_data)
    return cbom