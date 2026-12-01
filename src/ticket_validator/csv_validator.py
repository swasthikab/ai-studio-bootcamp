
import csv
from pydantic import ValidationError
from ticket_validator.models import Ticket


def validate_csv(file_path: str):
    valid_rows = []
    invalid_rows = []

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):
            try:
                Ticket.model_validate(row)
                valid_rows.append(row)
                print(f"Row {row_number}: Valid")

            except ValidationError as error:
                row["error"] = str(error)
                invalid_rows.append(row)
                print(f"Row {row_number}: Invalid")

    with open("data/valid_tickets.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(valid_rows)

    with open("data/invalid_tickets.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=reader.fieldnames + ["error"]
        )
        writer.writeheader()
        writer.writerows(invalid_rows)

    print(f"Valid tickets: {len(valid_rows)}")
    print(f"Invalid tickets: {len(invalid_rows)}")


if __name__ == "__main__":
    validate_csv("data/tickets.csv")

