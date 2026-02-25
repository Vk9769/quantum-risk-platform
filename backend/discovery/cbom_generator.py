# backend/discovery/cbom_generator.py

def generate_cbom(scan_data: dict):
    return {
        "asset": scan_data["domain"],
        "tls_version": scan_data["tls_version"],
        "cipher_suite": scan_data["cipher_suite"],
        "key_exchange": scan_data["key_exchange"],
        "exposure_level": "Public"
    }