from flask import Blueprint, render_template, request, redirect, session, flash
import json
from business.analyzer import analyze_email

user_bp = Blueprint("user", __name__, url_prefix="/user")


@user_bp.route("/inbox")
def inbox():
    if "user" not in session:
        return redirect("/login")

    return render_template("inbox.html")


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

    # 🔔 NOTIFIKASI HTML
    if analysis["status"] == "PHISHING":
        flash("⚠️ Email terdeteksi PHISHING!", "danger")
    else:
        flash("✅ Email aman (SAFE)", "success")

    return redirect("/user/inbox")
