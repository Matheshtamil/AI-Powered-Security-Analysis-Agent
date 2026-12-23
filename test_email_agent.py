
from agents.email_agent import analyze_email


email = """
From: support@example.com
Subject: Verify your account

Your account has been blocked.
Please verify your account immediately.

Click here:
https://example.com/login
""".lstrip()


result = analyze_email(email)

print("\n===== EMAIL SECURITY ANALYSIS =====")

for key, value in result.items():
    print(f"{key}: {value}")
