from flask import Blueprint, render_template, session, redirect
import json

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/dashboard")
def dashboard():
    if "user" not in session or session["user"]["role"] != "ADMIN":
        return redirect("/login")

    with open("data/reports.json") as f:
        reports = json.load(f)

    return render_template("admin_dashboard.html", reports=reports)
