from flask import Blueprint, render_template, request, redirect, session
import json
from business.analyzer import analyze_email

# ✅ HARUS DULUAN
user_bp = Blueprint("user", __name__, url_prefix="/user")


@user_bp.route("/inbox")
def inbox():
    if "user" not in session:
        return redirect("/login")

    return render_template("inbox.html")


@user_bp.route("/report", methods=["POST"])
def report():
    report_data = {
        "reported_by": session["user"]["username"],
        "email": request.form["email"],
        "status": "PENDING"
    }

    with open("data/reports.json") as f:
        reports = json.load(f)

    reports.append(report_data)

    with open("data/reports.json", "w") as f:
        json.dump(reports, f, indent=2)

    return redirect("/user/inbox")


@user_bp.route("/scan", methods=["POST"])
def scan_email():
    email = request.form["email"]
    result = analyze_email(email)
    return result
