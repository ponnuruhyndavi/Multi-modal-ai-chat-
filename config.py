
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


SUPPORTED_PROVIDERS = ["mock", "openai", "gemini"]

MAX_PROMPT_LENGTH = 2000


def validate_provider(provider):

    provider = provider.strip().lower()

    if provider not in SUPPORTED_PROVIDERS:
        raise ValueError("Unknown provider: " + provider)

    return provider


def validate_prompt(prompt):

    if not prompt or not prompt.strip():
        raise ValueError("Message cannot be empty.")

    if len(prompt) > MAX_PROMPT_LENGTH:
        raise ValueError("Message is too long.")

    return prompt.strip()


def check_credentials(provider):

    if provider == "openai":
        if not os.getenv("OPENAI_API_KEY"):
            raise ValueError("OpenAI API key is missing.")

    elif provider == "gemini":
        if not os.getenv("GEMINI_API_KEY"):
            raise ValueError("Gemini API key is missing.")

    return True


def classify_error(status_code):

    if status_code == 401:
        return "Authentication failed. Check credentials."

    elif status_code == 429:
        return "Rate limit exceeded. Retry later."

    elif status_code == 503:
        return "Provider temporarily unavailable."

    return "Unexpected provider error."


def estimate_cost(input_tokens, output_tokens):

    # Hypothetical example prices only.

    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token counts cannot be negative.")

    input_price = 0.002
    output_price = 0.006

    total = (
        input_tokens / 1000 * input_price
        + output_tokens / 1000 * output_price
    )

    return round(total, 6)


def get_weather(city):

    return f"Weather information for {city} is unavailable in mock mode."


def dispatch_tool(tool_name, arguments):

    allowed_tools = {
        "get_weather": get_weather
    }

    if tool_name not in allowed_tools:
        raise ValueError("Unknown tool: " + tool_name)

    return allowed_tools[tool_name](**arguments)
