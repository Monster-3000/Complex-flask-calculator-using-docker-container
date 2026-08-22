from flask import Flask
import os

def create_app():
    # Use package-relative templates directory (app/templates)
    app = Flask(__name__, template_folder='templates')

    # Secret key from environment (safe default for local/dev only)
    app.secret_key = os.environ.get("SECRET_KEY", "your_secret_key_here")

    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app
