
from tools.url_checker import check_url


def analyze_url(url):

    url_data = check_url(url)

    risk_score = 0
    risk_indicators = []

    # IP address instead of domain
    if url_data["has_ip"]:
        risk_score += 25
        risk_indicators.append("URL uses an IP address instead of a domain")

    # No HTTPS
    if not url_data["uses_https"]:
        risk_score += 10
        risk_indicators.append("URL does not use HTTPS")

    # Unusually long URL
    if url_data["url_length"] > 100:
        risk_score += 10
        risk_indicators.append("Unusually long URL")

    # @ symbol
    if url_data["has_at_symbol"]:
        risk_score += 20
        risk_indicators.append("URL contains @ symbol")

    # Multiple subdomains
    if url_data["subdomain_count"] > 2:
        risk_score += 15
        risk_indicators.append("URL contains multiple subdomains")

    # Suspicious keywords
    if url_data["suspicious_keywords"]:
        risk_score += 10
        risk_indicators.append(
            "Contains suspicious keywords: "
            + ", ".join(url_data["suspicious_keywords"])
        )

    # URL shortener
    if url_data["is_shortened"]:
        risk_score += 15
        risk_indicators.append("URL uses a URL shortening service")

    risk_score = min(risk_score, 100)

    if risk_score >= 50:
        risk_level = "High"
    elif risk_score >= 25:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "url": url,
        "domain": url_data["domain"],
        "risk_score": risk_score,
        "risk_level": risk_level,
        "risk_indicators": risk_indicators,
        "features": url_data
    }
