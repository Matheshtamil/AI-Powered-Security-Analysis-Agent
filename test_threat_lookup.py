
from tools.threat_lookup import lookup_url

url = "https://example.com/login"

result = lookup_url(url)

print("\n===== VIRUSTOTAL THREAT INTELLIGENCE =====")

for key, value in result.items():
    print(f"{key}: {value}")
