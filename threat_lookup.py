
import os
import requests
import base64
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("VIRUSTOTAL_API_KEY")

BASE_URL = "https://www.virustotal.com/api/v3/urls"


def lookup_url(url):

    # Check API key
    if not API_KEY:
        return {
            "url": url,
            "status": "Error",
            "message": "VirusTotal API key not found in .env file."
        }

    # Encode URL into VirusTotal URL ID format
    url_id = base64.urlsafe_b64encode(
        url.encode("utf-8")
    ).decode("utf-8").strip("=")

    headers = {
        "x-apikey": API_KEY
    }

    try:

        response = requests.get(
            f"{BASE_URL}/{url_id}",
            headers=headers,
            timeout=15
        )

        # No existing report
        if response.status_code == 404:
            return {
                "url": url,
                "status": "Not Found",
                "message": "No existing VirusTotal report found."
            }

        # Handle API errors
        response.raise_for_status()

        data = response.json()

        # Extract detection statistics
        stats = data["data"]["attributes"]["last_analysis_stats"]

        result = {
            "url": url,
            "status": "Report Found",
            "malicious": stats.get("malicious", 0),
            "suspicious": stats.get("suspicious", 0),
            "harmless": stats.get("harmless", 0),
            "undetected": stats.get("undetected", 0)
        }

        return result

    except requests.exceptions.Timeout:

        return {
            "url": url,
            "status": "Error",
            "message": "VirusTotal request timed out."
        }

    except requests.exceptions.HTTPError as error:

        return {
            "url": url,
            "status": "Error",
            "message": f"HTTP Error: {error.response.status_code}"
        }

    except requests.exceptions.RequestException as error:

        return {
            "url": url,
            "status": "Error",
            "message": str(error)
        }

    except (KeyError, ValueError):

        return {
            "url": url,
            "status": "Error",
            "message": "Unexpected VirusTotal response format."
        }
