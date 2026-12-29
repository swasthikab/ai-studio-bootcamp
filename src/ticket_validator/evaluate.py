import json
import csv
from pathlib import Path
from ticket_validator.triager import triage_complaint

BASE_DIR = Path(__file__).resolve().parents[2]

input_file = BASE_DIR / "data" / "complaints.json"

with open(input_file, "r", encoding="utf-8") as file:
    complaints = json.load(file)


def evaluate_prompt(version):
    results = []
    correct = 0

    for item in complaints:
        expected = item["expected"]

        try:
            actual = triage_complaint(item["complaint"], version)

            is_correct = all(
                str(actual[field]).lower() == str(expected[field]).lower()
                for field in ["equipment", "urgency", "hospital", "next_action"]
            )

            if is_correct:
                correct += 1

            results.append({
                "id": item["id"],
                "prompt_version": version,
                "correct": is_correct
            })

        except Exception as error:
            print(f"Complaint {item['id']} failed: {error}")

    accuracy = (correct / len(complaints)) * 100

    return results, correct, accuracy


if __name__ == "__main__":
    all_results = []

    for version in ["v1", "v2"]:
        results, correct, accuracy = evaluate_prompt(version)

        all_results.extend(results)

        print(f"\nPrompt {version}")
        print(f"Correct: {correct}/{len(complaints)}")
        print(f"Accuracy: {accuracy:.2f}%")

    output_file = BASE_DIR / "accuracy.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "prompt_version", "correct"]
        )
        writer.writeheader()
        writer.writerows(all_results)

    print("\nResults saved to accuracy.csv")