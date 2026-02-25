# backend/remediation/playbook_generator.py

def generate_playbook(cbom: dict):

    playbook = []

    if cbom["key_exchange"] == "RSA":
        playbook.append("Replace RSA with ML-KEM hybrid key exchange")

    if cbom["tls_version"] != "TLSv1.3":
        playbook.append("Upgrade to TLS 1.3")

    playbook.append("Enable hybrid PQC handshake using OQS-OpenSSL")
    playbook.append("Test compatibility in PQC sandbox before production rollout")

    return playbook