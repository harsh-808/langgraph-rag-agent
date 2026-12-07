# rag_agent_app/frontend/config.py

import os
from pathlib import Path
from dotenv import load_dotenv


def load_frontend_config():
    """
    Loads frontend environment variables from the project root .env file.
    """

    PROJECT_ROOT = Path(__file__).resolve().parent.parent
    ENV_PATH = PROJECT_ROOT / ".env"

    load_dotenv(dotenv_path=ENV_PATH)

    return {
        "FASTAPI_BASE_URL": os.getenv(
            "FASTAPI_BASE_URL",
            "http://localhost:8000"
        )
    }


FRONTEND_CONFIG = load_frontend_config()