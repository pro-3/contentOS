from enum import Enum


class WorkspaceRole(str, Enum):
    """Role of a user inside a workspace."""

    OWNER = "OWNER"
    ADMIN = "ADMIN"
    EDITOR = "EDITOR"
    VIEWER = "VIEWER"


class PlatformType(str, Enum):
    """Supported publishing platforms."""

    YOUTUBE = "YOUTUBE"
    INSTAGRAM = "INSTAGRAM"
    TIKTOK = "TIKTOK"
    LINKEDIN = "LINKEDIN"


class ProjectStatus(str, Enum):
    """Current lifecycle state of a project."""

    DRAFT = "DRAFT"
    RESEARCHING = "RESEARCHING"
    SCRIPTING = "SCRIPTING"
    PRODUCING = "PRODUCING"
    REVIEW = "REVIEW"
    PUBLISHING = "PUBLISHING"
    PUBLISHED = "PUBLISHED"
    FAILED = "FAILED"
    ARCHIVED = "ARCHIVED"


class AgentType(str, Enum):
    """Available AI agents."""

    RESEARCH = "RESEARCH"
    STRATEGIST = "STRATEGIST"
    SCRIPT_WRITER = "SCRIPT_WRITER"
    PRODUCER = "PRODUCER"
    SEO = "SEO"
    PUBLISHER = "PUBLISHER"


class AgentRunStatus(str, Enum):
    """Execution status of an AI agent."""

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"

class WorkspacePlan(str, Enum):
    """Subscription plan for a workspace."""
    FREE = "FREE"
    CREATOR = "CREATOR"
    PRO = "PRO"
    AGENCY = "AGENCY"
    ENTERPRISE = "ENTERPRISE"


class WorkspaceMemberRole(str, Enum):
    """Role of a member within a workspace."""
    OWNER = "OWNER"
    EDITOR = "EDITOR"
    VIEWER = "VIEWER"


class MemoryType(str, Enum):
    """Type of memory stored by an agent."""
    STYLE = "STYLE"
    PREFERENCE = "PREFERENCE"
    PERFORMANCE = "PERFORMANCE"
    BRAND_VOICE = "BRAND_VOICE"