
from agents.url_agent import analyze_url

url = "https://example.com/login"

result = analyze_url(url)

print("\n===== URL THREAT ANALYSIS =====")

print("URL:", result["url"])
print("Domain:", result["domain"])
print("Risk Score:", result["risk_score"])
print("Risk Level:", result["risk_level"])

print("\n===== RISK INDICATORS =====")

if result["risk_indicators"]:
    for indicator in result["risk_indicators"]:
        print("-", indicator)
else:
    print("No suspicious indicators detected.")
