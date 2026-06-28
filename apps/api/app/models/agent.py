import uuid
from datetime import datetime
from decimal import Decimal
from sqlalchemy import (
    String, Text, ForeignKey, Enum as SAEnum,
    DateTime, JSON, Integer, Numeric, Float, Boolean
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import BaseModel
from app.core.enums import AgentRunStatus, MemoryType


class AgentRun(BaseModel):
    __tablename__ = "agent_runs"

    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"), nullable=False)
    prompt_version_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("prompt_versions.id"))

    agent_name: Mapped[str] = mapped_column(String(100), nullable=False)
    model_used: Mapped[str | None] = mapped_column(String(100))
    provider: Mapped[str | None] = mapped_column(String(50))

    status: Mapped[AgentRunStatus] = mapped_column(
        SAEnum(AgentRunStatus), default=AgentRunStatus.PENDING, nullable=False
    )

    input: Mapped[dict | None] = mapped_column(JSON)
    reasoning: Mapped[str | None] = mapped_column(Text)
    output: Mapped[dict | None] = mapped_column(JSON)

    tokens_prompt: Mapped[int | None] = mapped_column(Integer)
    tokens_completion: Mapped[int | None] = mapped_column(Integer)
    cost_usd: Mapped[Decimal | None] = mapped_column(Numeric(10, 6))
    latency_ms: Mapped[int | None] = mapped_column(Integer)

    error: Mapped[str | None] = mapped_column(Text)
    retry_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    feedback_score: Mapped[int | None] = mapped_column(Integer)

    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    # Relationships
    project: Mapped["Project"] = relationship(back_populates="agent_runs")
    prompt_version: Mapped["PromptVersion | None"] = relationship()

    def __repr__(self):
        return f"<AgentRun {self.agent_name} [{self.status}]>"


class PromptVersion(BaseModel):
    __tablename__ = "prompt_versions"

    agent_name: Mapped[str] = mapped_column(String(100), nullable=False)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    system_prompt: Mapped[str] = mapped_column(Text, nullable=False)
    user_prompt_template: Mapped[str] = mapped_column(Text, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    notes: Mapped[str | None] = mapped_column(Text)

    def __repr__(self):
        return f"<PromptVersion {self.agent_name} v{self.version}>"


class AgentMemory(BaseModel):
    __tablename__ = "agent_memories"

    channel_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("channels.id"), nullable=False)
    agent_name: Mapped[str] = mapped_column(String(100), nullable=False)

    memory_type: Mapped[MemoryType] = mapped_column(
        SAEnum(MemoryType), nullable=False
    )

    key: Mapped[str] = mapped_column(String(255), nullable=False)
    value: Mapped[dict] = mapped_column(JSON, nullable=False)
    confidence: Mapped[float] = mapped_column(Float, default=0.5, nullable=False)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    # Relationships
    channel: Mapped["Channel"] = relationship(back_populates="agent_memories")

    def __repr__(self):
        return f"<AgentMemory {self.agent_name}:{self.key}>"