import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-key")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-secret")

    # Rate limiting
    RATELIMIT_DEFAULT = "100 per hour"

    # Elastic
    ELASTIC_HOST = os.getenv("ELASTIC_HOST", "http://localhost:9200")
