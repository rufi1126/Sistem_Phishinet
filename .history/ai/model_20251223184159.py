def predict_phishing(text):
    keywords = ["klik", "verify", "login", "akun"]
    score = 0

    for word in keywords:
        if word in text.lower():
            score += 0.25

    return min(score, 1.0)
