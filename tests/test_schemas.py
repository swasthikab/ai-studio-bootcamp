
import pytest
from pydantic import ValidationError
from ticket_validator.schemas import TicketTriage


def test_valid_ticket():
    ticket = TicketTriage(
        equipment="MRI Machine",
        urgency="High",
        hospital="Apollo Hospital",
        next_action="Arrange urgent inspection"
    )

    assert ticket.equipment == "MRI Machine"
    assert ticket.urgency == "High"


def test_invalid_urgency():
    with pytest.raises(ValidationError):
        TicketTriage(
            equipment="X-ray Machine",
            urgency="Critical",
            hospital="City Hospital",
            next_action="Call technician"
        )


def test_missing_hospital():
    ticket = TicketTriage(
        equipment="CT Scanner",
        urgency="Medium",
        hospital=None,
        next_action="Arrange inspection"
    )

    assert ticket.hospital is None
