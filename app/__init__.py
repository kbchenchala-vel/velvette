from flask import Flask, jsonify
from .config import Config
from .extensions import jwt, limiter
from .routes.auth import auth_bp
from .routes.products import product_bp
from .utils.logger import setup_logger

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    jwt.init_app(app)
    limiter.init_app(app)

    # Setup logging
    setup_logger(app)

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(product_bp, url_prefix="/products")

    # Health endpoint
    @app.route("/health")
    def health():
        return jsonify({"status": "ok"})

    return app
