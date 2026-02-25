# backend/analysis/crypto_analyzer.py

def analyze_crypto(cbom: dict):
    key_exchange = cbom["key_exchange"]

    if key_exchange == "RSA":
        return "classical_vulnerable"

    if key_exchange == "ECC":
        return "classical_vulnerable"

    return "unknown"