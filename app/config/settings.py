import os
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()


class Config:
    APP_NAME = os.getenv("APP_NAME", "SecureApp")
    ENV = os.getenv("FLASK_ENV", "development")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    SECRET_KEY = os.getenv("SECRET_KEY", "change_me")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    PORT = int(os.getenv("PORT", 5000))


config = Config()
