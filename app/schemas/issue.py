from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class IssueCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str | None = None
    priority: str
    assigne_id: int | None = None
    labels: list[int] | None = None

