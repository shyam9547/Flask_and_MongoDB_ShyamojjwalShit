import os
from urllib.parse import quote_plus
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "fallback-dev-secret-key")
    DEBUG = os.getenv("FLASK_DEBUG", "True").lower() in ("true", "1", "yes")
    PORT = int(os.getenv("PORT", 5000))

    DATA_FILE = os.path.join(BASE_DIR, "data.json")

    CLUSTER_URL = os.getenv("CLUSTER_URL", "").strip()
    MONGO_USERNAME = os.getenv("MONGO_USERNAME", "").strip()
    MONGO_PASSWORD = os.getenv("MONGO_PASSWORD", "").strip()
    MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "devops_assignment_db").strip()
    MONGO_COLLECTION_NAME = os.getenv("MONGO_COLLECTION_NAME", "submissions").strip()

    @classmethod
    def get_mongo_uri(cls) -> str:
        raw_uri = os.getenv("MONGO_URI", "").strip()

        # Use explicit MONGO_URI if provided and not left as template placeholder
        if raw_uri and "<username>" not in raw_uri and "<cluster-url>" not in raw_uri:
            return raw_uri

        # Otherwise build URI from individual components
        if not (cls.CLUSTER_URL and cls.MONGO_USERNAME and cls.MONGO_PASSWORD):
            raise ValueError(
                "MongoDB configuration incomplete: set either MONGO_URI or "
                "CLUSTER_URL, MONGO_USERNAME, and MONGO_PASSWORD in .env."
            )

        encoded_user = quote_plus(cls.MONGO_USERNAME)
        encoded_pass = quote_plus(cls.MONGO_PASSWORD)

        return (
            f"mongodb+srv://{encoded_user}:{encoded_pass}@{cls.CLUSTER_URL}/"
            f"?retryWrites=true&w=majority"
        )