
import joblib

from pathlib import Path
from tools.email_parser import parse_email


# Load trained model and vectorizer
BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(BASE_DIR / "models" / "phishing_model.pkl")
vectorizer = joblib.load(BASE_DIR / "models" / "vectorizer.pkl")


def analyze_email(raw_email):

    # Step 1: Parse email
    email_data = parse_email(raw_email)

    # Step 2: Extract email text
    email_text = email_data["full_text"]

    # Step 3: Convert text into numerical features
    email_vector = vectorizer.transform([email_text])

    # Step 4: Predict email type
    prediction = model.predict(email_vector)[0]

    # Step 5: Get prediction probabilities
    probabilities = model.predict_proba(email_vector)[0]

    probability_map = dict(zip(model.classes_, probabilities))

    confidence = float(probability_map[prediction]) * 100

    phishing_probability = float(
        probability_map.get("Phishing Email", 0)
    ) * 100

    # Step 6: Prepare analysis result
    result = {
        "sender": email_data["sender"],
        "subject": email_data["subject"],
        "urls": email_data["urls"],
        "prediction": prediction,
        "confidence": round(confidence, 2),
        "phishing_probability": round(phishing_probability, 2)
    }

    return result
