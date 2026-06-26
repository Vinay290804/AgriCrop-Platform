import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "agricrop-dev-secret")
    JWT_SECRET = os.getenv("JWT_SECRET", "agricrop-jwt-secret")
    MONGO_URI = os.getenv("MONGO_URI", "")
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
    MAX_CONTENT_LENGTH = 8 * 1024 * 1024
    ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}

