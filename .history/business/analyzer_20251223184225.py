from ai.model import predict_phishing

def analyze_email(text):
    score = predict_phishing(text)

    if score >= 0.6:
        return "PHISHING", score
    return "AMAN", score
