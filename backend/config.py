# backend/config.py

RISK_WEIGHTS = {
    "rsa": 40,
    "ecc": 30,
    "tls_1_2": 20,
    "public_exposure": 20,
    "long_lifetime": 20
}

RISK_THRESHOLDS = {
    "low": 30,
    "medium": 60
}

SUPPORTED_PQC_KEYWORDS = [
    "kyber",
    "ml-kem",
    "dilithium",
    "falcon"
]