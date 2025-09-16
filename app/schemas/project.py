from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    key: str = Field(min_length=1, max_length=20)
    description: str | None = None

class ProjectUpdate(BaseModel):
    description: str | None = None
    name: str | None = Field(default=None, max_length=120, min_length=1)

class ProjectRead(BaseModel):
    id: int
    name: str
    key: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)

class ProjectMemberUpsert(BaseModel):
    userId: int
    role: str