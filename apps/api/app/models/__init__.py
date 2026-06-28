# Import all models here so Alembic autogenerate can find them
from app.models.base import BaseModel
from app.models.workspace import User, Workspace, WorkspaceMember
from app.models.channel import Channel
from app.models.project import Project, ProjectStatus
from app.models.agent import AgentRun, PromptVersion, AgentMemory

__all__ = [
    "BaseModel",
    "User",
    "Workspace",
    "WorkspaceMember",
    "Channel",
    "Project",
    "ProjectStatus",
    "AgentRun",
    "PromptVersion",
    "AgentMemory",
]
