import uuid
from enum import Enum
from datetime import datetime
from sqlalchemy import String, Text, ForeignKey, Enum as SAEnum, DateTime, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import BaseModel
from app.core.enums import ProjectStatus


class Project(BaseModel):
    __tablename__ = "projects"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id"), nullable=False)
    channel_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("channels.id"), nullable=False)
    created_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)

    topic: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[ProjectStatus] = mapped_column(
        SAEnum(ProjectStatus), default=ProjectStatus.DRAFT, nullable=False
    )
    current_agent: Mapped[str | None] = mapped_column(String(100))  # which agent is running now

    # Flexible extra data — target duration, language override, special instructions, etc.
    extra: Mapped[dict | None] = mapped_column(JSON)

    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    # Relationships
    workspace: Mapped["Workspace"] = relationship()
    channel: Mapped["Channel"] = relationship(back_populates="projects")
    creator: Mapped["User"] = relationship()
    agent_runs: Mapped[list["AgentRun"]] = relationship(back_populates="project")

    # Layer 2 — added in Migration 002
    # research_reports, scripts, scenes, assets, videos, publications

    def __repr__(self):
        return f"<Project '{self.topic[:40]}' [{self.status}]>"
