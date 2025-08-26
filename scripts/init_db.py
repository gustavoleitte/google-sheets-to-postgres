# scripts/init_db.py
import os
from flask import Flask
from models import db

def main():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('POSTGRES_URI')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    with app.app_context():
        db.create_all()
        print("✅ Schema criado/validado.")

if __name__ == "__main__":
    main()
