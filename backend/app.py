import os
from importlib import import_module

from flask import Flask, jsonify, send_from_directory

try:
    CORS = import_module("flask_cors").CORS
except ImportError:
    CORS = None

from config import Config
from routes.analytics_routes import analytics_bp
from routes.auth_routes import auth_bp
from routes.disease_routes import disease_bp
from routes.farm_routes import farm_bp
from routes.moisture_routes import moisture_bp


def create_app():
    app = Flask(__name__, static_folder="../frontend", static_url_path="")
    app.config.from_object(Config)
    if CORS:
        CORS(app)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    app.register_blueprint(auth_bp)
    app.register_blueprint(farm_bp)
    app.register_blueprint(disease_bp)
    app.register_blueprint(moisture_bp)
    app.register_blueprint(analytics_bp)

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok", "service": "AgriCrop API"})

    @app.get("/")
    def index():
        return send_from_directory(app.static_folder, "index.html")

    return app


if __name__ == "__main__":
    create_app().run(debug=True, host="127.0.0.1", port=5000)
