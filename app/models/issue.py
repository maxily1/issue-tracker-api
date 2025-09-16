from typing import List

from sqlalchemy import String, Enum, Index, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, IssueStatus, Priority


class Issue(TimestampMixin, Base):
    __tablename__ = "issues"
    __table_args__ = (
        Index(
            "ix_issue_project_status_priority_updated",
            "project_id", "status", "priority", "updated_at"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True, nullable=False)

    title: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    description: Mapped[str | None] = mapped_column(default=None)

    status: Mapped[IssueStatus] = mapped_column(
        Enum(IssueStatus, name="issue_status"),
        default=IssueStatus.open,
        nullable=False,
    )
    priority: Mapped[Priority | None] = mapped_column(
        Enum(Priority, name="priority"),
        default=None,
        nullable=True,
    )

    assignee_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    reporter_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    project: Mapped["Project"] = relationship(back_populates="issues")
    assignee: Mapped["User"] = relationship(
        foreign_keys=[assignee_id],
        back_populates="assigned_issues",
    )
    reporter: Mapped["User"] = relationship(
        foreign_keys=[reporter_id],
        back_populates="reported_issues",
    )

    labels: Mapped[List["Label"]] = relationship(
        secondary="issue_labels",
        back_populates="issues",
    )

    comments: Mapped[List["Comment"]] = relationship(
        back_populates="issue",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
