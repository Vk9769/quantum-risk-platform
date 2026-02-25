# backend/classification/classifier.py

def classify(cbom: dict):
    if cbom["key_exchange"] in ["RSA", "ECC"]:
        return "Legacy"

    return "Unknown"