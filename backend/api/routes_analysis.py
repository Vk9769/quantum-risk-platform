# backend/api/routes_analysis.py

from fastapi import APIRouter
from discovery.tls_scanner import scan_tls
from discovery.cbom_generator import generate_cbom
from analysis.risk_engine import calculate_risk
from classification.classifier import classify

router = APIRouter()

@router.get("/analyze")
def analyze(domain: str):
    scan_data = scan_tls(domain)
    cbom = generate_cbom(scan_data)

    score, level = calculate_risk(cbom)
    classification = classify(cbom)

    return {
        "domain": domain,
        "risk_score": score,
        "risk_level": level,
        "classification": classification
    }