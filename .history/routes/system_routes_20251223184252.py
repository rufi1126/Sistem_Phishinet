from flask import Blueprint

system_bp = Blueprint("system", __name__, url_prefix="/system")

@system_bp.route("/scan")
def scan():
    return "System scanning emails..."
