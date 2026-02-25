# backend/analysis/ai_explainer.py

def generate_ai_explanation(cbom, risk_level, classification, timeline):
    """
    AI-style cybersecurity explanation.
    (Rule-based simulation of LLM explanation)
    """

    domain = cbom["asset"]
    key_exchange = cbom["key_exchange"]
    tls_version = cbom["tls_version"]

    explanation = f"""
Quantum Risk Analysis Summary for {domain}:

The system is currently using {tls_version} with {key_exchange} key exchange.

Risk Level: {risk_level}
Classification: {classification}

Quantum Threat Assessment:
According to current projections, this encryption may be vulnerable within {timeline}.

Security Impact:
Attackers could perform 'Harvest Now, Decrypt Later' attacks by capturing encrypted traffic today and decrypting it once quantum computers mature.

Recommended Action:
Migrate towards hybrid Post-Quantum Cryptography (PQC) implementations and validate configurations before deployment.

This analysis helps prioritize migration planning based on real quantum threat timelines.
"""

    return explanation.strip()