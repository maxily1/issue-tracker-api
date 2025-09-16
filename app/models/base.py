# This will include common mixins & enums
from datetime import datetime
import enum
from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase

class Base(DeclarativeBase):
    pass

class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

class Role(str, enum.Enum):
    owner = "owner"
    maintainer = "maintainer"
    reporter = "reporter"
    viewer = "viewer"

class IssueStatus(str, enum.Enum):
    open = "open"
    in_progress = "in_progress"
    done = "done"

class Priority(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"