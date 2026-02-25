# backend/discovery/api_mapper.py

import requests
from urllib.parse import urlparse
import re


def extract_external_domains(html: str, base_domain: str):
    """
    Extract external URLs from HTML content.
    """

    urls = re.findall(r'https?://[^\s"\']+', html)

    external_domains = set()

    for url in urls:
        try:
            parsed = urlparse(url)
            domain = parsed.netloc

            if base_domain not in domain:
                external_domains.add(domain)

        except Exception:
            continue

    return list(external_domains)


def detect_api_endpoints(html: str):
    """
    Detect possible API endpoints from HTML.
    """

    api_patterns = [
        r'/api/[^\s"\']+',
        r'https?://[^\s"\']+/api/[^\s"\']+'
    ]

    endpoints = set()

    for pattern in api_patterns:
        matches = re.findall(pattern, html)
        endpoints.update(matches)

    return list(endpoints)


def map_apis(domain: str):
    """
    Main API mapper function.
    """

    try:
        url = f"https://{domain}"

        response = requests.get(url, timeout=5)

        html = response.text

        external_services = extract_external_domains(html, domain)
        api_endpoints = detect_api_endpoints(html)

        return {
            "domain": domain,
            "external_services": external_services,
            "api_endpoints": api_endpoints
        }

    except Exception as e:
        return {
            "domain": domain,
            "external_services": [],
            "api_endpoints": [],
            "error": str(e)
        }