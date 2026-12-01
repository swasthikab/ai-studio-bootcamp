from pydantic import ValidationError
from ticket_validator.models import Ticket

try:
    ticket = Ticket(
        ticket_id=-5,
        customer_name="Ravi",
        issue="Internet not working",
        priority="High"
    )

    print(ticket)

except ValidationError as error:
    print("Invalid ticket data:")
    print(error)