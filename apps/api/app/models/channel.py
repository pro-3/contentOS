import uuid
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import BaseModel


class Channel(BaseModel):
    __tablename__ = "channels"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id"), nullable=False)

    # YouTube connection
    yt_channel_id: Mapped[str | None] = mapped_column(String(255))
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    niche: Mapped[str | None] = mapped_column(String(100))
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)

    # YouTube OAuth tokens (encrypted at app layer)
    yt_access_token: Mapped[str | None] = mapped_column(Text)
    yt_refresh_token: Mapped[str | None] = mapped_column(Text)

    # Channel defaults
    default_voice_id: Mapped[str | None] = mapped_column(String(100))  # ElevenLabs voice ID
    brand_voice: Mapped[str | None] = mapped_column(Text)              # free-text style guide

    # Relationships
    workspace: Mapped["Workspace"] = relationship(back_populates="channels")
    projects: Mapped[list["Project"]] = relationship(back_populates="channel")
    agent_memories: Mapped[list["AgentMemory"]] = relationship(back_populates="channel")

    def __repr__(self):
        return f"<Channel {self.name}>"
