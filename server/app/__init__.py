from flask import Flask
from flask_cors import CORS
from app.routes import main_bp
from app.database import db_bp


app = Flask(__name__)
app.register_blueprint(main_bp)
app.register_blueprint(db_bp)
CORS(app, origins=["http://localhost:3000", "http://127.0.0.1:3000"])

