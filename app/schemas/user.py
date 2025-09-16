from datetime import datetime
from pydantic import BaseModel, Field, EmailStr, ConfigDict

class UserCreate(BaseModel):
    email: EmailStr
    name: str = Field(min_length=1, max_length=120)
    password: str = Field(min_length=8)

class UserUpdate(BaseModel):
    name: str | None = Field(default=None, max_length=120, min_length=1)
    password: str | None = Field(default=None, min_length=8)

class UserRead(BaseModel):
    id: int
    email: EmailStr
    name: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)