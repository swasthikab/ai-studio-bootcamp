
from pydantic import BaseModel, Field
from typing import Literal


class TicketTriage(BaseModel):
    equipment: str = Field(description="Name of the equipment having a problem")

    urgency: Literal["Low", "Medium", "High"] = Field(
        description="Urgency level of the complaint"
    )

    hospital: str | None = Field(
        description="Name of the hospital, or None if not mentioned"
    )

    next_action: str = Field(
        description="Recommended action to solve the problem"
    )
