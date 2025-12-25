from flask import Blueprint, render_template, request, redirect, session
import json

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        with open("data/users.json") as f:
            users = json.load(f)

        for user in users:
            if user["username"].strip() == username and user["password"].strip() == password:
                session["user"] = user

                if user["role"] == "ADMIN":
                    return redirect("/admin/dashboard")
                return redirect("/user/inbox")

        return "Login gagal"

    return render_template("login.html")
