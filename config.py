import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    APP_ENV = os.environ.get('APP_ENV', 'development').strip().lower()
    SECRET_KEY = os.environ.get('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///' + str(BASE_DIR / 'livesgym.db'))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = os.environ.get('FLASK_DEBUG', 'false').strip().lower() in {'1', 'true', 'yes'}
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    SESSION_COOKIE_SECURE = APP_ENV == 'production'
