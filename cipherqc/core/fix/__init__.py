"""Fix engine for CipherQC.

Tier 1: Deterministic rewrites (ast-grep, OpenRewrite)
Tier 2: LLM-drafted patches with verification
Tier 3: Migration plans as GitHub issues
"""

from cipherqc.core.fix.tier1 import (
    FixResult,
    apply_config_fix,
    can_tier1_fix,
    generate_fix,
)

__all__ = [
    "FixResult",
    "apply_config_fix",
    "can_tier1_fix",
    "generate_fix",
]
