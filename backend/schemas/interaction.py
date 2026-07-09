from datetime import date, time
from typing import List, Optional

from pydantic import BaseModel


class InteractionCreate(BaseModel):

    hcp_name: str

    interaction_type: str

    interaction_date: Optional[date] = None

    interaction_time: Optional[time] = None

    attendees: Optional[List[str]] = None

    topics_discussed: Optional[List[str]] = None

    materials_shared: Optional[List[str]] = None

    samples_distributed: Optional[List[str]] = None

    sentiment: Optional[str] = None

    outcome: Optional[str] = None

    follow_up_actions: Optional[List[str]] = None

    discussion_summary: Optional[str] = None


class InteractionResponse(InteractionCreate):

    id: int

    model_config = {
        "from_attributes": True
    }