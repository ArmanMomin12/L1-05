import os
from dotenv import load_dotenv

load_dotenv()

# Groq Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.3-70b-versatile"

# Logging
LOG_FILE = "logs/llm_logs.json"
ERROR_LOG_FILE = "logs/errors.log"