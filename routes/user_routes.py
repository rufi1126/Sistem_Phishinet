from flask import Blueprint, render_template, request, redirect, session, flash
import json
from business.analyzer import analyze_email

# ✅ Blueprint HARUS DI ATAS
user_bp = Blueprint("user", __name__, url_prefix="/user")


@user_bp.route("/inbox")
def inbox():
    if "user" not in session:
        return redirect("/login")
    return render_template("inbox.html")


@user_bp.route("/scan", methods=["POST"])
def scan():
    email_text = request.form["email"]
    analysis = analyze_email(email_text)

    if analysis["status"] == "PHISHING":
        flash("⚠️ HASIL SCAN: Email terdeteksi PHISHING!", "danger")
    else:
        flash("✅ HASIL SCAN: Email aman (SAFE)", "success")

    return redirect("/user/inbox")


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

    flash("📌 Laporan berhasil dikirim ke admin", "success")
    return redirect("/user/inbox")
