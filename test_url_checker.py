
from tools.url_checker import check_url

url = "https://example.com/login"

result = check_url(url)

print("\n===== URL SECURITY ANALYSIS =====")

for key, value in result.items():
    print(f"{key}: {value}")
