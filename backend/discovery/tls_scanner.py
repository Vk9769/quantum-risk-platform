# backend/discovery/tls_scanner.py

import ssl
import socket
from utils.helpers import extract_key_exchange


def scan_tls(domain: str):
    context = ssl.create_default_context()

    with socket.create_connection((domain, 443), timeout=5) as sock:
        with context.wrap_socket(sock, server_hostname=domain) as ssock:
            tls_version = ssock.version()
            cipher = ssock.cipher()

            cipher_name = cipher[0]
            key_exchange = extract_key_exchange(cipher_name, tls_version)

            return {
                "domain": domain,
                "tls_version": tls_version,
                "cipher_suite": cipher_name,
                "key_exchange": key_exchange
            }