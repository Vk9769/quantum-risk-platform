def extract_key_exchange(cipher_name: str, tls_version: str):
    """
    Detect key exchange based on TLS version and cipher name.
    """

    # TLS 1.3 uses ephemeral key exchange automatically
    if tls_version == "TLSv1.3":
        return "ECDHE"   # modern forward secrecy

    if "RSA" in cipher_name:
        return "RSA"

    if "ECDHE" in cipher_name or "ECC" in cipher_name:
        return "ECDHE"

    return "UNKNOWN"