from flask import Blueprint, render_template
import json
from business.analyzer import analyze_email

user_bp = Blueprint("user", __name__, url_prefix="/user")

@user_bp.route("/inbox")
def inbox():
    with open("data/emails.json") as f:
        emails = json.load(f)

    result = []
    for e in emails:
        status, score = analyze_email(e["content"])
        result.append({**e, "status": status, "score": score})

    return render_template("inbox.html", emails=result)
