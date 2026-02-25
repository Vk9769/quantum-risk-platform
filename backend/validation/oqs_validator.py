# backend/validation/oqs_validator.py

from config import SUPPORTED_PQC_KEYWORDS


def validate_config(remediation_steps: list):
    """
    Simulated PQC validation.
    Checks if remediation includes PQC algorithms.
    """

    for step in remediation_steps:
        for keyword in SUPPORTED_PQC_KEYWORDS:
            if keyword.lower() in step.lower():
                return "Hybrid-Ready"

    return "Legacy"