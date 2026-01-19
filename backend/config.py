import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Storage paths
STORE_PATH = "store.pkl"
VECTOR_DB_DIR = Path("vector_db")
VISUALIZATIONS_DIR = Path("visualizations")
UPLOADS_DIR = Path("uploads")

# Embedding settings
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
COLLECTION_NAME = "educational_docs"
TOP_K_RESULTS = 10  # Increased to retrieve more context

# LLM settings (FREE OPTIONS - No API keys required!)
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")  # Default: ollama (FREE)
LLM_MODEL = os.getenv("LLM_MODEL", "tinyllama")
# Optional legacy API keys (not needed for ollama)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
# HuggingFace API key for image generation and alternative LLM
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY", "")
MAX_TOKENS = 8192  # Increased for much more detailed responses (was 4096)
TEMPERATURE = 0.7

# Document processing
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
SUPPORTED_FILE_TYPES = [".pdf", ".txt", ".md", ".docx", ".html"]

# Visualization settings
DPI = 100
IMAGE_WIDTH = 800
IMAGE_HEIGHT = 600

# Educational settings
DIFFICULTY_LEVELS = ["elementary", "high_school", "undergraduate", "graduate", "expert"]
SUPPORTED_LANGUAGES = ["en", "es", "fr", "de", "zh", "hi", "ar", "ja"]

# Create directories
VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)
VISUALIZATIONS_DIR.mkdir(parents=True, exist_ok=True)
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)
VISUALIZATIONS_DIR.mkdir(parents=True, exist_ok=True)
