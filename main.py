import time
from config import validate_provider, validate_prompt, estimate_cost
from providers import get_provider, safe_generate
from chat_manager import Conversation


def main():

    print("=" * 45)
    print("       MULTI-MODEL AI CHAT")
    print("=" * 45)

    print("1. Mock")
    print("2. OpenAI")
    print("3. Gemini")

    choice = input("\nSelect provider: ").strip()

    provider_options = {
        "1": "mock",
        "2": "openai",
        "3": "gemini"
    }

    provider_name = provider_options.get(
        choice, choice.lower()
    )

    try:
        provider_name = validate_provider(provider_name)
        provider = get_provider(provider_name)

    except ValueError as error:
        print("Error:", error)
        return

    conversation = Conversation("current_conversation")

    print("\nSelected provider:", provider_name)
    print("Type 'exit' to quit.")

    while True:

        try:
            prompt = input("\nYou: ")

            if prompt.strip().lower() == "exit":
                print("Chat ended successfully.")
                break

            try:
                prompt = validate_prompt(prompt)

            except ValueError as error:
                print("Input error:", error)
                continue

            start_time = time.perf_counter()

            response = safe_generate(provider, prompt)

            end_time = time.perf_counter()

            latency = round(end_time - start_time, 4)

            print("Observed latency:", latency, "seconds")
            print("Result status:", response["status"])

            print("AI:", response["text"])

            if response["status"] == "success":
                conversation.add_message("user", prompt)
                conversation.add_message(
                    "assistant", response["text"]
                )

            print(
                "Estimated example cost: $",
                estimate_cost(10, 20)
            )

        except (EOFError, KeyboardInterrupt):
            print("\nChat ended safely.")
            break


if __name__ == "__main__":
    main()

