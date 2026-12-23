
from agents.email_agent import analyze_email
from agents.url_agent import analyze_url
from agents.threat_intel_agent import analyze_threat_intelligence
from agents.threat_explanation_agent import explain_threat


def investigate_email(raw_email):

    # 1. Email analysis
    email_result = analyze_email(raw_email)

    urls = email_result["urls"]

    url_results = []

    # 2. URL and threat intelligence analysis
    for url in urls:

        url_analysis = analyze_url(url)

        threat_intelligence = analyze_threat_intelligence(url)

        combined_result = {
            "url_analysis": url_analysis,
            "threat_intelligence": threat_intelligence
        }

        url_results.append(combined_result)

    # 3. LLM threat explanation
    explanation = explain_threat(
        raw_email,
        email_result,
        url_results
    )

    # 4. Complete investigation
    investigation = {
        "email_analysis": email_result,
        "url_investigation": url_results,
        "threat_explanation": explanation
    }

    return investigation
