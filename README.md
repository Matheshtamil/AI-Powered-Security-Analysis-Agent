
# 🛡️ AI Security Analyst Agent

An AI-powered cybersecurity project designed to analyze suspicious emails, identify potential phishing attacks, and generate intelligent security explanations using Machine Learning and Large Language Models.

## 📌 Project Overview

The AI Security Analyst Agent combines Machine Learning and Generative AI to investigate suspicious emails and assist in identifying potential cybersecurity threats.

It uses a trained phishing detection model to classify emails and a locally running LLM (Llama 3.2) to explain the prediction, highlight suspicious indicators, and recommend security actions.

The project is designed to evolve into a multi-agent security investigation system capable of analyzing emails, URLs, and files.

## 🎯 Objectives

- Detect phishing emails using Machine Learning.
- Extract important information from suspicious emails.
- Identify suspicious indicators in email content.
- Generate AI-powered security explanations.
- Recommend appropriate security actions.
- Build a modular architecture for multi-agent threat investigation.

## 🧠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| Pandas | Dataset processing |
| Scikit-learn | Phishing detection model |
| TF-IDF | Text feature extraction |
| Logistic Regression | Email classification |
| Ollama | Local LLM execution |
| Llama 3.2 | Threat explanation |
| Joblib | Model serialization |
| Regex | Email and URL extraction |
| Git & GitHub | Version control |

## 🏗️ Project Architecture

```text
AI Security Analyst/
│
├── agents/
│   ├── email_agent.py
│   ├── threat_explanation_agent.py
│   ├── url_agent.py
│   ├── file_agent.py
│   ├── threat_intel_agent.py
│   ├── report_agent.py
│   └── orchestrator.py
│
├── tools/
│   ├── email_parser.py
│   ├── url_checker.py
│   ├── file_scanner.py
│   ├── hash_generator.py
│   └── threat_lookup.py
│
├── models/
│   ├── phishing_model.pkl
│   └── vectorizer.pkl
│
├── dataset/
│   └── Phishing_Email.csv
│
├── database/
│   ├── db.py
│   └── schema.sql
│
├── reports/
│
├── train_model.py
├── test_email_parser.py
├── test_email_agent.py
├── test_threat_explanation.py
├── app.py
├── requirements.txt
└── README.md
```

*Note: The email analysis and threat explanation components are implemented. Other modules represent planned project components.*

## ⚙️ Implemented Features

### 1. Phishing Email Detection

- Trained a Machine Learning model using a phishing email dataset.
- Applied TF-IDF vectorization to convert email text into numerical features.
- Used Logistic Regression for binary email classification.
- Calculates prediction confidence and phishing probability.

### 2. Email Parsing

Extracts important email information:

- Sender address
- Email subject
- Email body
- Embedded URLs

### 3. AI Threat Explanation

Uses Llama 3.2 through Ollama to:

- Explain the Machine Learning prediction.
- Identify suspicious email indicators.
- Explain potential security risks.
- Generate security recommendations.
- Treat email content as untrusted input.

## 📊 Model Performance

The phishing detection model achieved the following results on the held-out test dataset:

| Metric | Result |
|---|---:|
| Accuracy | 97.45% |
| Phishing Precision | 96% |
| Phishing Recall | 98% |
| Phishing F1-score | 97% |
| Safe Email Precision | 98% |
| Safe Email Recall | 97% |

### Confusion Matrix

```text
                 Predicted
                 Phishing  Safe

Actual Phishing     1427     35
Actual Safe           60   2205
```

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Security-Analyst.git
```

### 2. Navigate to the project

```bash
cd AI-Security-Analyst
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and start Ollama

Download Ollama from:

https://ollama.com/

Download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

### 6. Train the phishing detection model

```bash
python train_model.py
```

### 7. Run the threat explanation test

```bash
python test_threat_explanation.py
```

## 🔍 Example Output

```text
===== AI SECURITY ANALYSIS =====

Prediction: Phishing Email
Confidence: 95.43 %

===== THREAT EXPLANATION =====

Security Analysis: Phishing Email Investigation

1. Explanation of ML Prediction:
The email was classified as phishing.

2. Suspicious Indicators:
- Urgent account verification request.
- Account-blocking warning.
- Embedded login URL.

3. Possible Risks:
The message may attempt to create urgency
and encourage users to disclose credentials.

4. Recommended Security Actions:
- Avoid clicking suspicious links.
- Verify requests through official channels.
- Do not share sensitive information.
```

## 🔐 Security Considerations

- Email content is treated as untrusted input.
- The LLM is instructed not to follow instructions embedded in suspicious emails.
- ML predictions are not treated as definitive proof of malicious activity.
- URL reputation must be independently verified.
- Suspicious files should never be executed directly during analysis.

## 🔮 Future Enhancements

- Develop an intelligent URL Analysis Agent.
- Implement static file analysis and malware detection.
- Integrate VirusTotal and other threat intelligence services.
- Develop a multi-agent orchestration system using LangGraph.
- Generate comprehensive security investigation reports.
- Integrate MySQL for investigation history and threat records.
- Develop a web-based security dashboard.

## 👨‍💻 Author

**Mathesh**

B.Tech – Artificial Intelligence and Data Science

Interested in Artificial Intelligence, Generative AI, Machine Learning and Cybersecurity.

---

⭐ If you find this project interesting, consider giving it a star!
