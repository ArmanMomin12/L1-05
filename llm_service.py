from openai import OpenAI
from config import GROQ_API_KEY, MODEL_NAME

# Initialize Groq client
client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


def get_llm_response(prompt: str) -> str:
    """
    Send prompt to Groq LLM and return response.
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    prompt = "Explain Artificial Intelligence in one sentence."

    reply = get_llm_response(prompt)

    print(reply)