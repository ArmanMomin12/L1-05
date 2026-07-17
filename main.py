from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from llm_service import get_llm_response
from token_counter import calculate_total_tokens
from observability import (
    start_timer,
    calculate_latency,
    get_timestamp,
    generate_session_id
)
from logger_service import save_log, log_error

app = FastAPI(title="LLM Observability and Logging")


# Request Model
class ChatRequest(BaseModel):
    prompt: str


@app.get("/")
def home():
    return {
        "message": "Welcome to LLM Observability and Logging API",
        "docs": "/docs"
    }

# Health Check Endpoint
@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "message": "LLM Observability API is running."
    }


# Chat Endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    try:
        # Generate Session ID
        session_id = generate_session_id()

        # Start Timer
        start_time = start_timer()

        # Get Response from LLM
        response = get_llm_response(request.prompt)

        # Calculate Latency
        latency = calculate_latency(start_time)

        # Count Tokens
        token_usage = calculate_total_tokens(
            request.prompt,
            response
        )

        # Create Log
        log_data = {
            "timestamp": get_timestamp(),
            "session_id": session_id,
            "prompt": request.prompt,
            "response": response,
            "latency": latency,
            "prompt_tokens": token_usage["prompt_tokens"],
            "response_tokens": token_usage["response_tokens"],
            "total_tokens": token_usage["total_tokens"],
            "status": "success"
        }

        # Save Log
        save_log(log_data)

        # Return Response
        return {
            "session_id": session_id,
            "response": response,
            "latency": latency,
            "token_usage": token_usage
        }

    except Exception as e:

        log_error(str(e))

        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )