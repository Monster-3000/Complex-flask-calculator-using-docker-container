from flask import Flask
import os

def create_app():
    # Set template_folder to the absolute path where templates are located inside container
    app = Flask(__name__, template_folder=os.path.join(os.getcwd(), 'templates'))

    # Set secret key for session and flash from environment variable
    app.secret_key = os.environ.get("SECRET_KEY", "your_secret_key_here")  # Uses env var or fallback

    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app


