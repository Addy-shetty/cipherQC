"""Policy models for compliance profiles."""

from datetime import date
from typing import Annotated, Any

from pydantic import BaseModel, Field


class PolicyRule(BaseModel):
    """A rule within a policy profile."""

    id: Annotated[str, Field(description="Unique rule identifier")]
    description: str = ""

    # Matching criteria
    matches: Annotated[dict[str, Any], Field(description="Asset predicates to match")]

    # Outcome
    severity: Annotated[str, Field(pattern="^(Critical|High|Medium|Low)$")]
    deadline: date | None = None
    allowed_replacements: list[str] = Field(default_factory=list)
    hybrid_allowed: bool = True

    # Documentation
    citation: Annotated[str, Field(description="Source document reference")]

    model_config = {"frozen": True}


class PolicyProfile(BaseModel):
    """A compliance policy profile."""

    name: Annotated[str, Field(description="Profile identifier, e.g., 'nist-ir-8547'")]
    version: str = "1.0.0"
    description: str = ""
    source_url: str | None = None

    rules: list[PolicyRule] = Field(default_factory=list)

    model_config = {"frozen": True}


class PolicyViolation(BaseModel):
    """A finding's violation of a specific policy rule."""

    id: Annotated[str, Field(description="Unique identifier (UUID)")]
    finding_id: str
    rule_id: str
    profile_name: str

    severity: str
    deadline: date | None = None
    allowed_replacements: list[str] = Field(default_factory=list)
    hybrid_allowed: bool = True
    citation: str = ""

    model_config = {"frozen": True}
