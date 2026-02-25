# backend/models/schemas.py

from pydantic import BaseModel


class ScanResponse(BaseModel):
    domain: str
    tls_version: str
    cipher_suite: str
    key_exchange: str


class AnalysisResponse(BaseModel):
    domain: str
    risk_score: int
    risk_level: str
    classification: str