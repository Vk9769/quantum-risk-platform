# backend/analysis/quantum_timeline.py

def estimate_quantum_break(cbom: dict):
    """
    Estimate quantum vulnerability timeline.
    (Simulated intelligence model)
    """

    key_exchange = cbom["key_exchange"]

    if key_exchange == "RSA":
        return "5-8 years (High Quantum Risk)"

    if key_exchange == "ECDHE":
        return "8-12 years (Medium Quantum Risk)"

    if key_exchange == "PQC":
        return "Quantum Safe"

    return "Unknown Risk Timeline"