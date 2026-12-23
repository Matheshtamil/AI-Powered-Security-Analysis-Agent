
from agents.threat_intel_agent import analyze_threat_intelligence

url = "https://example.com/login"

result = analyze_threat_intelligence(url)

print("\n===== THREAT INTELLIGENCE ANALYSIS =====")

for key, value in result.items():
    print(f"{key}: {value}")
