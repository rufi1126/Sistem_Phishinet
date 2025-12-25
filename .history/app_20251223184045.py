from flask import Flask
from routes.admin_routes import admin_bp
from routes.user_routes import user_bp
from routes.system_routes import system_bp
import config

app = Flask(__name__)
app.secret_key = config.SECRET_KEY

app.register_blueprint(admin_bp)
app.register_blueprint(user_bp)
app.register_blueprint(system_bp)

if __name__ == "__main__":
    app.run(debug=True)
