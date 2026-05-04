import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///lokal.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    EXCHANGE_RATE = 21.0
    CURRENCIES = ['USD', 'ZiG']
    WHATSAPP_BASE_URL = "https://wa.me/"
    POTRAZ_COMPLIANT = True
    UPLOAD_FOLDER = 'lokal/static/uploads'
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB
