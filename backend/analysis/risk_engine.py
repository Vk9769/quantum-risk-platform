# backend/analysis/risk_engine.py

from config import RISK_WEIGHTS, RISK_THRESHOLDS


def calculate_risk(cbom: dict):
    score = 0

    if cbom["key_exchange"] == "RSA":
        score += RISK_WEIGHTS["rsa"]

    if cbom["key_exchange"] == "ECC":
        score += RISK_WEIGHTS["ecc"]

    if cbom["tls_version"] == "TLSv1.2":
        score += RISK_WEIGHTS["tls_1_2"]

    score += RISK_WEIGHTS["public_exposure"]
    score += RISK_WEIGHTS["long_lifetime"]

    if score < RISK_THRESHOLDS["low"]:
        level = "LOW"
    elif score < RISK_THRESHOLDS["medium"]:
        level = "MEDIUM"
    else:
        level = "CRITICAL"

    return score, level