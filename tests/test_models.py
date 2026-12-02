
import pytest
from pydantic import ValidationError
from ticket_validator.models import Ticket


def test_valid_ticket():
    ticket = Ticket(
        ticket_id=101,
        customer_name="Ravi",
        issue="Internet problem",
        priority="High"
    )
    assert ticket.ticket_id == 101


def test_negative_ticket_id():
    with pytest.raises(ValidationError):
        Ticket(
            ticket_id=-5,
            customer_name="Ravi",
            issue="Internet problem",
            priority="High"
        )


def test_empty_customer_name():
    with pytest.raises(ValidationError):
        Ticket(
            ticket_id=101,
            customer_name="",
            issue="Internet problem",
            priority="High"
        )


def test_invalid_priority():
    with pytest.raises(ValidationError):
        Ticket(
            ticket_id=101,
            customer_name="Ravi",
            issue="Internet problem",
            priority="Urgent"
        )


def test_empty_issue():
    with pytest.raises(ValidationError):
        Ticket(
            ticket_id=101,
            customer_name="Ravi",
            issue="",
            priority="High"
        )
