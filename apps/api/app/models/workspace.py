import uuid
from enum import Enum
from sqlalchemy import String, Text, ForeignKey, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import BaseModel
from app.core.enums import WorkspacePlan, WorkspaceMemberRole

class User(BaseModel):
    __tablename__ = "users"

    supabase_id: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    full_name: Mapped[str | None] = mapped_column(String(255))
    avatar_url: Mapped[str | None] = mapped_column(Text)

    # Relationships
    workspaces: Mapped[list["Workspace"]] = relationship(back_populates="owner")
    workspace_memberships: Mapped[list["WorkspaceMember"]] = relationship(back_populates="user")

    def __repr__(self):
        return f"<User {self.email}>"


class Workspace(BaseModel):
    __tablename__ = "workspaces"

    owner_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    plan: Mapped[WorkspacePlan] = mapped_column(
        SAEnum(WorkspacePlan), default=WorkspacePlan.FREE, nullable=False
    )

    # AI config — workspace-level (BYOK)
    ai_provider: Mapped[str | None] = mapped_column(String(50))   # gemini | openai | ollama
    ai_api_key_enc: Mapped[str | None] = mapped_column(Text)      # encrypted at app layer

    # Relationships
    owner: Mapped["User"] = relationship(back_populates="workspaces")
    members: Mapped[list["WorkspaceMember"]] = relationship(back_populates="workspace")
    channels: Mapped[list["Channel"]] = relationship(back_populates="workspace")

    def __repr__(self):
        return f"<Workspace {self.slug}>"


class WorkspaceMember(BaseModel):
    __tablename__ = "workspace_members"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id"), nullable=False)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    role: Mapped[WorkspaceMemberRole] = mapped_column(
        SAEnum(WorkspaceMemberRole), default=WorkspaceMemberRole.VIEWER, nullable=False
    )

    # Relationships
    workspace: Mapped["Workspace"] = relationship(back_populates="members")
    user: Mapped["User"] = relationship(back_populates="workspace_memberships")

    def __repr__(self):
        return f"<WorkspaceMember {self.user_id} in {self.workspace_id} as {self.role}>"
