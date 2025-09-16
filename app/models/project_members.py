from typing import List
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

# import Base and TimestampMixin
from app.models.base import Base

class Project_Members(Base):
    project_id: Mapped[int] = mapped_column()