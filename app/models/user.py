from typing import List
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

# import Base and TimestampMixin
from app.models.base import Base, TimestampMixin

class User(TimestampMixin, Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    # Relationships (resolved once Issue/Comment exist)
    reported_issues: Mapped[List["Issue"]] = relationship(
        back_populates="reporter",
        foreign_keys="Issue.reporter_id",
    )
    assigned_issues: Mapped[List["Issue"]] = relationship(
        back_populates="assignee",
        foreign_keys="Issue.assignee_id",
    )
    comments: Mapped[List["Comment"]] = relationship(
        back_populates="author",
    )