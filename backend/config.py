import os
from pathlib import Path
from dotenv import load_dotenv

# Locate .env in the project root (one level above backend)
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"

# Load environment variables from that exact file
load_dotenv(dotenv_path=ENV_PATH, override=True)


# Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Tavily
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# Embedding Model
EMBED_MODEL = os.getenv(
    "EMBED_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Document paths
DOC_SOURCE_DIR = os.getenv("DOC_SOURCE_DIR", "data")


if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is missing from .env")
