"""Finding models representing discovered crypto issues."""

import hashlib
from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, Field, computed_field

from cipherqc.core.model.assets import CryptoAsset
from cipherqc.core.model.location import Evidence, Location


class Layer(StrEnum):
    """Where the crypto was found."""

    CODE = "code"
    CONFIG = "config"
    CERT = "cert"
    DEPENDENCY = "dependency"
    PROTOCOL = "protocol"
    IAC = "iac"


class Usage(StrEnum):
    """How the crypto is used."""

    KEY_ESTABLISHMENT = "key_establishment"
    SIGNATURE = "signature"
    ENCRYPTION = "encryption"
    HASH = "hash"
    AGILITY_BLOCKER = "agility_blocker"


class Reachability(StrEnum):
    """Code reachability classification."""

    PROD = "prod"
    TEST = "test"
    EXAMPLE = "example"
    VENDORED = "vendored"


class FindingStatus(StrEnum):
    """Lifecycle status of a finding."""

    OPEN = "open"
    FIX_DRAFTED = "fix_drafted"
    TESTS_PASSED = "tests_passed"
    IN_REVIEW = "in_review"
    MERGED = "merged"
    ROLLED_BACK = "rolled_back"
    PLAN_CREATED = "plan_created"
    ACCEPTED_RISK = "accepted_risk"


class FixTier(StrEnum):
    """Fix complexity tier."""

    T1 = "T1"  # Deterministic rewrite
    T2 = "T2"  # LLM-drafted patch
    T3 = "T3"  # Migration plan only


class Finding(BaseModel):
    """A discovered quantum-vulnerable or weak crypto usage."""

    id: Annotated[str, Field(description="Unique identifier (UUID)")]
    scan_id: str
    asset: CryptoAsset
    location: Location
    evidence: Evidence

    layer: Layer
    usage: Usage
    reachability: Reachability = Reachability.PROD

    rule_id: Annotated[str, Field(description="Detection rule that found this")]
    risk_score: Annotated[int, Field(ge=0, le=100)] = 0
    risk_factors: list[str] = Field(default_factory=list)

    status: FindingStatus = FindingStatus.OPEN
    fix_tier: FixTier | None = None

    policy_violations: list["PolicyViolationRef"] = Field(default_factory=list)

    @computed_field  # type: ignore[prop-decorator]
    @property
    def fingerprint(self) -> str:
        """Stable fingerprint surviving line shifts."""
        components = [
            self.rule_id,
            _normalize_path(self.location.file_path),
            self.evidence.snippet_hash,
        ]
        return hashlib.sha256("|".join(components).encode()).hexdigest()[:16]

    @computed_field  # type: ignore[prop-decorator]
    @property
    def severity(self) -> str:
        """Severity based on risk score."""
        if self.risk_score >= 80:
            return "Critical"
        if self.risk_score >= 60:
            return "High"
        if self.risk_score >= 35:
            return "Medium"
        return "Low"

    model_config = {"frozen": True}


class PolicyViolationRef(BaseModel):
    """Reference to a policy violation."""

    rule_id: str
    profile_name: str
    severity: str
    deadline: str | None = None


def _normalize_path(path: str) -> str:
    """Normalize path for fingerprinting."""
    parts = path.replace("\\", "/").split("/")
    significant = [p for p in parts if p and p not in (".", "..")]
    return "/".join(significant[-3:]) if len(significant) > 3 else "/".join(significant)


# Import here to avoid circular dependency
from cipherqc.core.model.policy import PolicyViolation  # noqa: E402, F401
