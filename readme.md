# LLM Observability and Logging

## Project Overview

This project demonstrates observability and monitoring for an LLM-based application. It provides REST APIs using FastAPI and records important runtime metrics such as prompts, responses, latency, approximate token usage, and request status.

The application uses the Groq API (OpenAI-compatible SDK) to generate responses from an LLM and stores structured logs in JSON format for monitoring and analysis.

---

## Features

- FastAPI-based REST API
- Health Check API
- Chat API
- Prompt Logging
- Response Logging
- Response Latency Measurement
- Approximate Token Usage Tracking
- Structured JSON Logging
- Error Logging

---

## Technologies Used

- Python
- FastAPI
- Groq API
- OpenAI Python SDK
- Python Logging Module
- JSON
- python-dotenv

---

## Project Structure

```
LLM_Observability_Logging/
│
├── main.py
├── llm_service.py
├── logger_service.py
├── observability.py
├── token_counter.py
├── config.py
├── requirements.txt
├── README.md
│
├── logs/
│   ├── llm_logs.json
│   └── errors.log
│
├── docs/
│   └── observability_strategy.md
│
└── screenshots/
```

---

## API Endpoints

### GET /health

Returns the application health status.

Example Response

```json
{
  "status": "Healthy",
  "message": "LLM Observability API is running."
}
```

---

### POST /chat

Accepts a prompt and returns the LLM response.

Example Request

```json
{
  "prompt": "What is AI?"
}
```

Example Response

```json
{
  "session_id": "...",
  "response": "...",
  "latency": 0.82,
  "token_usage": {
    "prompt_tokens": 3,
    "response_tokens": 14,
    "total_tokens": 17
  }
}
```

---

## Logged Information

For every request the application logs:

- Timestamp
- Session ID
- User Prompt
- LLM Response
- Latency
- Prompt Tokens
- Response Tokens
- Total Tokens
- Request Status

---

## Running the Project

Install dependencies

```bash
pip install -r requirements.txt
```

Run the server

```bash
uvicorn main:app --reload
```

Open Swagger

```
http://127.0.0.1:8000/docs
```

---

## Future Improvements

- Streamlit Dashboard
- Real Token Counting using tiktoken
- Database Storage
- Grafana Dashboard
- Prometheus Integration

---

## Author

Arman Momin