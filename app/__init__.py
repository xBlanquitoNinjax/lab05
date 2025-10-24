from flask import Flask
import os

def create_app():
    # Especificar explícitamente la carpeta de templates
    template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'views')
    app = Flask(__name__, template_folder=template_dir)
    app.secret_key = 'lab05-secret-key'
    
    # Registrar blueprints
    from app.controllers.profesor_controller import profesor_bp
    app.register_blueprint(profesor_bp)
    
    return app