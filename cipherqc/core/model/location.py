"""Location and evidence models for findings."""

import hashlib
from typing import Annotated

from pydantic import BaseModel, Field, computed_field


class Location(BaseModel):
    """Where a crypto asset was found."""

    file_path: Annotated[str, Field(description="Relative path from repo root")]
    line: Annotated[int, Field(ge=1, description="1-indexed line number")]
    column: Annotated[int | None, Field(ge=0)] = None
    end_line: int | None = None
    end_column: int | None = None

    @computed_field  # type: ignore[prop-decorator]
    @property
    def display(self) -> str:
        """Human-readable location string."""
        if self.column:
            return f"{self.file_path}:{self.line}:{self.column}"
        return f"{self.file_path}:{self.line}"

    model_config = {"frozen": True}


class Evidence(BaseModel):
    """Evidence supporting a finding."""

    snippet: Annotated[str, Field(description="Code snippet (may be redacted)")]
    snippet_hash: Annotated[str, Field(description="SHA-256 of normalized snippet")]
    tool: Annotated[str, Field(description="Tool that produced this evidence")]
    tool_version: str | None = None
    rule_id: str | None = None
    confidence: Annotated[float, Field(ge=0.0, le=1.0)] = 1.0
    is_redacted: bool = False

    model_config = {"frozen": True}

    @classmethod
    def create(
        cls,
        snippet: str,
        tool: str,
        tool_version: str | None = None,
        rule_id: str | None = None,
        confidence: float = 1.0,
        redact: bool = False,
    ) -> "Evidence":
        """Create evidence with computed hash."""
        normalized = _normalize_snippet(snippet)
        snippet_hash = hashlib.sha256(normalized.encode()).hexdigest()

        display_snippet = "[REDACTED - private key material]" if redact else snippet

        return cls(
            snippet=display_snippet,
            snippet_hash=snippet_hash,
            tool=tool,
            tool_version=tool_version,
            rule_id=rule_id,
            confidence=confidence,
            is_redacted=redact,
        )


def _normalize_snippet(snippet: str) -> str:
    """Normalize snippet for stable hashing across line shifts."""
    lines = snippet.strip().splitlines()
    normalized_lines = [line.strip() for line in lines if line.strip()]
    return "\n".join(normalized_lines)
