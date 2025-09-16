# Making sure Alembic can discover metadata by importing models here.

from app.models.base import Base, TimestampMixin, Role, IssueStatus, Priority
from app.models.user import User
from app.models.project import Project, ProjectMember
from app.models.issue import Issue
from app.models.label import Label, IssueLabel
from app.models.comment import Comment

__all__ = [
    "Base", "TimestampMixin", "Role", "IssueStatus", "Priority",
    "User", "Project", "ProjectMember",
    "Issue", "Label", "IssueLabel", "Comment",
]
