from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type
import anthropic
import csv
from datetime import datetime
import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

client = Anthropic(api_key=api_key)

def log_cost(model, input_tokens, output_tokens):
    input_price = 1.00
    output_price = 5.00

    cost = (
        (input_tokens * input_price / 1_000_000)
        + (output_tokens * output_price / 1_000_000)
    )

    with open("cost_log.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "timestamp",
                "model",
                "input_tokens",
                "output_tokens",
                "estimated_cost_usd"
            ])

        writer.writerow([
            datetime.now().isoformat(),
            model,
            input_tokens,
            output_tokens,
            round(cost, 8)
        ])

@retry(
    retry=retry_if_exception_type((
        anthropic.RateLimitError,
        anthropic.InternalServerError
    )),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    stop=stop_after_attempt(3)
)
def get_response(messages):
    with client.messages.stream(
        model="claude-haiku-4-5-20251001",
        max_tokens=300,
        system="You are a friendly AI assistant. Explain answers in simple and easy language.",
        temperature=0.7,
        messages=messages
    ) as stream:

        for text in stream.text_stream:
            print(text, end="", flush=True)

        return stream.get_final_message()



messages = []

print("Welcome to my AI chatbot!")
print("Type 'exit' to stop.\n")


while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chat ended!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    print("Claude: ", end="", flush=True)

    response = get_response(messages)

    log_cost(
        model="claude-haiku-4-5-20251001",
        input_tokens=response.usage.input_tokens,
        output_tokens=response.usage.output_tokens
    )

    print("\n")

    messages.append({
        "role": "assistant",
        "content": response.content[0].text
    })
