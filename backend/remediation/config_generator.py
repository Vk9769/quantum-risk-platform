# backend/remediation/config_generator.py

def generate_remediation(cbom: dict):
    steps = []

    if cbom["key_exchange"] == "RSA":
        steps.append("Replace RSA with ML-KEM hybrid key exchange")

    if cbom["tls_version"] != "TLSv1.3":
        steps.append("Upgrade TLS to TLS 1.3")

    steps.append("Enable PQC hybrid mode using OQS OpenSSL")

    return steps