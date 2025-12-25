def is_phishing_rule_based(text):
    keywords = ["login", "verify", "password", "urgent", "click link"]
    for k in keywords:
        if k.lower() in text.lower():
            return True
    return False
