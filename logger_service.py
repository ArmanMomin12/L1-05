import json
import logging
import os

from config import LOG_FILE, ERROR_LOG_FILE

# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure error logging
logging.basicConfig(
    filename=ERROR_LOG_FILE,
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def save_log(log_data: dict):
    """
    Save structured log data to a JSON file.

    Args:
        log_data (dict): Dictionary containing log information.
    """
    logs = []

    # Load existing logs if available
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as file:
                content = file.read().strip()
                if content:
                    logs = json.loads(content)
        except json.JSONDecodeError:
            logs = []

    # Append the new log entry
    logs.append(log_data)

    # Save updated logs
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(logs, file, indent=4)


def log_error(error_message: str):
    """
    Log application errors.

    Args:
        error_message (str): Error message.
    """
    logging.error(error_message)


if __name__ == "__main__":

    sample_log = {
        "timestamp": "2026-07-14 20:00:00",
        "session_id": "123456",
        "prompt": "What is AI?",
        "response": "Artificial Intelligence is the simulation of human intelligence.",
        "latency": 1.45,
        "prompt_tokens": 3,
        "response_tokens": 9,
        "total_tokens": 12,
        "status": "success"
    }

    save_log(sample_log)

    print("Log saved successfully!")