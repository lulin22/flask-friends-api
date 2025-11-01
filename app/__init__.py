from flask import Flask
from app.routes import api
from app.utils import setup_logging

def create_app():
    """Application factory"""
    app = Flask(__name__)
    
    # Setup logging
    setup_logging()
    
    # Register blueprints
    app.register_blueprint(api)
    
    return app