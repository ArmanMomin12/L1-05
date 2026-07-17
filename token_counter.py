"""
Utility functions for approximate token counting.
For this project, we approximate one word as one token.
"""

def count_tokens(text: str) -> int:
    """
    Count approximate number of tokens in a text.

    Args:
        text (str): Input text.

    Returns:
        int: Approximate token count.
    """
    if not text:
        return 0

    return len(text.split())


def calculate_total_tokens(prompt: str, response: str) -> dict:
    """
    Calculate prompt, response, and total token counts.

    Args:
        prompt (str): User prompt.
        response (str): LLM response.

    Returns:
        dict: Token usage statistics.
    """
    prompt_tokens = count_tokens(prompt)
    response_tokens = count_tokens(response)

    return {
        "prompt_tokens": prompt_tokens,
        "response_tokens": response_tokens,
        "total_tokens": prompt_tokens + response_tokens
    }

if __name__ == "__main__":
    prompt = "What is Artificial Intelligence?"
    response = "Artificial Intelligence is the simulation of human intelligence by machines."

    usage = calculate_total_tokens(prompt, response)

    print(usage)