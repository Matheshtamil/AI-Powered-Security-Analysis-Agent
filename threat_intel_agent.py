
from tools.threat_lookup import lookup_url


def analyze_threat_intelligence(url):

    result = lookup_url(url)

    if result["status"] != "Report Found":

        return {
            "url": url,
            "threat_status": "Unknown",
            "risk_level": "Unverified",
            "malicious_count": None,
            "suspicious_count": None,
            "message": result.get("message", "No threat report available.")
        }

    malicious = result["malicious"]
    suspicious = result["suspicious"]
    harmless = result["harmless"]
    undetected = result["undetected"]

    total_detections = malicious + suspicious + harmless + undetected

    if malicious > 0:
        threat_status = "Malicious"
        risk_level = "High"

    elif suspicious > 0:
        threat_status = "Suspicious"
        risk_level = "Medium"

    else:
        threat_status = "No Threat Detected"
        risk_level = "No Detection"

    return {
        "url": url,
        "threat_status": threat_status,
        "risk_level": risk_level,
        "malicious_count": malicious,
        "suspicious_count": suspicious,
        "harmless_count": harmless,
        "undetected_count": undetected,
        "total_engines": total_detections
    }
