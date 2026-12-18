
import os
import json
from pathlib import Path

from config import check_credentials


FIXTURE_PATH = Path(__file__).parent / "fixtures" / "responses.json"


def normalize_response(provider, text, status="success"):

    if status == "error":
        return {
            "provider": provider,
            "status": "error",
            "text": text
        }

    if not text or not text.strip():
        return {
            "provider": provider,
            "status": "empty",
            "text": "The provider returned an empty response."
        }

    return {
        "provider": provider,
        "status": "success",
        "text": text.strip()
    }


class MockProvider:

    def __init__(self):
        with open(FIXTURE_PATH, "r", encoding="utf-8") as file:
            self.fixtures = json.load(file)

    def generate(self, prompt):
        return normalize_response(
            "mock",
            f"Mock AI response: {prompt}"
        )

    def generate_fixture(self, scenario):

        if scenario not in self.fixtures:
            raise ValueError("Unknown fixture scenario.")

        fixture = self.fixtures[scenario]

        return normalize_response(
            "mock",
            fixture["text"],
            fixture["status"]
        )


class OpenAIProvider:

    def generate(self, prompt):

        check_credentials("openai")

        model = os.getenv("OPENAI_MODEL")

        if not model:
            raise ValueError("OPENAI_MODEL is missing.")

        from openai import OpenAI

        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        response = client.responses.create(
            model=model,
            input=prompt
        )

        return normalize_response(
            "openai",
            response.output_text or ""
        )


class GeminiProvider:

    def generate(self, prompt):

        check_credentials("gemini")

        model = os.getenv("GEMINI_MODEL")

        if not model:
            raise ValueError("GEMINI_MODEL is missing.")

        from google import genai

        client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        response = client.models.generate_content(
            model=model,
            contents=prompt
        )

        return normalize_response(
            "gemini",
            response.text or ""
        )


def get_provider(provider_name):

    providers = {
        "mock": MockProvider,
        "openai": OpenAIProvider,
        "gemini": GeminiProvider
    }

    if provider_name not in providers:
        raise ValueError("Unknown provider selected.")

    return providers[provider_name]()


def safe_generate(provider, prompt):

    try:
        return provider.generate(prompt)

    except Exception as error:

        return {
            "provider": type(provider).__name__,
            "status": "error",
            "text": f"Provider error: {error}"
        }
