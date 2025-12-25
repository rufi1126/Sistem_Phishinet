from business.analyzer import is_phishing_rule_based

@user_bp.route("/scan", methods=["POST"])
def scan_email():
    email = request.form["email"]

    if is_phishing_rule_based(email):
        message = "⚠️ Email terdeteksi PHISHING"
    else:
        message = "✅ Email aman"

    return message
