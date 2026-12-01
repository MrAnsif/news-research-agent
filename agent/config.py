import os

from dotenv import load_dotenv

load_dotenv()

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "")
NVIDIA_BASE_URL = os.getenv("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")
NVIDIA_MODEL = os.getenv("NVIDIA_MODEL", "minimaxai/minimax-m3.1-flash")

MAX_STEPS = int(os.getenv("MAX_STEPS", "8"))          # hard cap on tool calls
LOOKBACK_DAYS = int(os.getenv("LOOKBACK_DAYS", "7"))  # "last week"

HTTP_TIMEOUT = 12        # seconds per HTTP request
LLM_RETRIES = 4          # attempts per LLM call (exponential backoff)

ARTICLE_STORE_CHARS = 6000    # max article text kept in the evidence store
WRITER_MAX_ITEMS = 14         # max evidence items shown to the report writer
WRITER_CHAR_BUDGET = 26000    # total evidence characters shown to the writer
