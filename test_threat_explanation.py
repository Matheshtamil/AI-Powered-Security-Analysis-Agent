
from agents.email_agent import analyze_email
from agents.threat_explanation_agent import explain_threat


email = """
From: support@example.com
Subject: Verify your account

Your account has been blocked.
Please verify your account immediately.

Click here:
https://example.com/login
""".lstrip()


# ML analysis
result = analyze_email(email)

# LLM explanation
explanation = explain_threat(email, result)

print("\n===== AI SECURITY ANALYSIS =====")
print("\nPrediction:", result["prediction"])
print("Confidence:", result["confidence"], "%")

print("\n===== THREAT EXPLANATION =====")
print(explanation)
