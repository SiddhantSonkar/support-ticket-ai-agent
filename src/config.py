# src/config.py
import os
from dotenv import load_dotenv

load_dotenv()

# Model and API
MODEL = os.environ["MODEL"]
ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]

# Paths
DOCS_DIR = "docs"
CHROMA_PATH = "./.chroma"
COLLECTION_NAME = "help_center"
LOG_FILE = "runs.jsonl"

# Chunking
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100

# Retrieval
TOP_K = 4
MAX_DISTANCE = 0.6   # skip the LLM call if the best chunk is farther than this

# Generation and spending limits
MAX_OUTPUT_TOKENS = 500
MAX_INPUT_TOKENS_PER_REQUEST = 6000

MODEL = os.environ["MODEL"]
ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]