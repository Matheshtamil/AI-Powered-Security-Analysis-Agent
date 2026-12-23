
from agents.orchestrator import investigate_email


email = """
From: support@example.com
Subject: Verify your account

Your account has been blocked.
Please verify your account immediately.

Click here:
https://example.com/login

Another link:
http://192.168.1.100/verify
""".lstrip()


result = investigate_email(email)


print("\n========== AI SECURITY INVESTIGATION ==========")

# Email analysis
email_result = result["email_analysis"]

print("\n===== EMAIL ANALYSIS =====")
print("Sender:", email_result["sender"])
print("Subject:", email_result["subject"])
print("Prediction:", email_result["prediction"])
print("Confidence:", email_result["confidence"], "%")


# URL investigation
print("\n===== URL INVESTIGATION =====")

for item in result["url_investigation"]:

    url_result = item["url_analysis"]
    threat_result = item["threat_intelligence"]

    print("\nURL:", url_result["url"])
    print("Heuristic Risk:", url_result["risk_level"])
    print("Risk Score:", url_result["risk_score"])
    print("Threat Status:", threat_result["threat_status"])

    print("Malicious:", threat_result.get("malicious_count"))
    print("Suspicious:", threat_result.get("suspicious_count"))


# LLM explanation
print("\n===== AI SECURITY REPORT =====")
print(result["threat_explanation"])
