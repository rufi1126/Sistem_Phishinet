from business.analyzer import analyze_email

@user_bp.route("/report", methods=["POST"])
def report():
    email_text = request.form["email"]
    analysis = analyze_email(email_text)

    report_data = {
        "reported_by": session["user"]["username"],
        "email": email_text,
        "status": analysis["status"]
    }

    with open("data/reports.json") as f:
        reports = json.load(f)

    reports.append(report_data)

    with open("data/reports.json", "w") as f:
        json.dump(reports, f, indent=2)

    # 🔔 Notifikasi otomatis
    if analysis["status"] == "PHISHING":
        return "⚠️ PERINGATAN: Email terdeteksi PHISHING!"

    return redirect("/user/inbox")
