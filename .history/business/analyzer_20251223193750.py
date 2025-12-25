# business/analyzer.py

import json

def analyze_email(email_text):
    """
    Analisis sederhana phishing (rule-based)
    Return: dict hasil analisis
    """

    phishing_keywords = [
        "verify account",
        "click link",
        "urgent",
        "password",
        "bank",
        "login now"
    ]

    score = 0
    email_lower = email_text.lower()

    for keyword in phishing_keywords:
        if keyword in email_lower:
            score += 1

    result = {
        "email": email_text,
        "score": score,
        "status": "PHISHING" if score >= 2 else "SAFE"
    }

    return result
