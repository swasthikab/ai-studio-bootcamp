from typing import Literal
from pydantic import BaseModel, Field


class Ticket(BaseModel):
    ticket_id: int = Field(gt=0)
    customer_name: str = Field(min_length=1)
    issue: str = Field(min_length=1)
    priority: Literal["Low", "Medium", "High"]
    