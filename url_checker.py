
import re
import ipaddress
from urllib.parse import urlparse


def check_url(url):

    parsed_url = urlparse(url)

    domain = parsed_url.hostname or ""

    # Check whether the hostname is an IP address
    try:
        ipaddress.ip_address(domain)
        has_ip = True
    except ValueError:
        has_ip = False

    # HTTPS check
    uses_https = parsed_url.scheme.lower() == "https"

    # URL length
    url_length = len(url)

    # Check @ symbol
    has_at_symbol = "@" in url

    # Count subdomains
    if has_ip:
        subdomain_count = 0
    else:
        subdomain_count = max(0, len(domain.split(".")) - 2)

    # Suspicious keywords
    suspicious_keywords = [
        "login",
        "verify",
        "account",
        "password",
        "banking",
        "signin",
        "secure"
    ]

    found_keywords = [
        keyword for keyword in suspicious_keywords
        if keyword in url.lower()
    ]

    # URL shorteners
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "cutt.ly"
    ]

    is_shortened = domain.lower() in shorteners

    return {
        "url": url,
        "domain": domain,
        "has_ip": has_ip,
        "uses_https": uses_https,
        "url_length": url_length,
        "has_at_symbol": has_at_symbol,
        "subdomain_count": subdomain_count,
        "suspicious_keywords": found_keywords,
        "is_shortened": is_shortened
    }
