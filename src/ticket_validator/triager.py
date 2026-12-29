import os
import json
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic
from pydantic import ValidationError
from ticket_validator.schemas import TicketTriage

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

BASE_DIR = Path(__file__).resolve().parents[2]


def triage_complaint(complaint, prompt_version="v1"):
    prompt = (BASE_DIR / "prompts" / f"{prompt_version}.txt").read_text()

    messages = [
        {
            "role": "user",
            "content": prompt.replace("{complaint}", complaint)
        }
    ]

    for attempt in range(2):
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=300,
            messages=messages,
            tools=[
                {
                    "name": "submit_ticket_triage",
                    "description": "Return structured hospital equipment complaint information",
                    "input_schema": TicketTriage.model_json_schema()
                }
            ],
            tool_choice={"type": "tool", "name": "submit_ticket_triage"}
        )

        for block in response.content:
            if block.type == "tool_use":
                try:
                    ticket = TicketTriage.model_validate(block.input)
                    return ticket.model_dump()

                except ValidationError:
                    messages.append({
                        "role": "assistant",
                        "content": response.content
                    })
                    messages.append({
                        "role": "user",
                        "content": "Your output did not match the required schema. Please correct it and try again."
                    })

    raise ValueError("Claude returned invalid ticket information twice.")


if __name__ == "__main__":
    complaint = input("Enter hospital complaint: ")

    try:
        result = triage_complaint(complaint)
        print("\nTicket Details:")
        print(json.dumps(result, indent=4))

    except Exception as error:
        print("Error:", error)