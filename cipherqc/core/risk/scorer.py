"""Risk scoring for CipherQC findings.

Scores findings 0-100 with explainable factors based on:
- Usage type (key establishment, signature, encryption, hash)
- Exposure level (internet, internal, offline)
- Data lifetime
- Classical weakness
- Certificate expiry vs policy deadline
- Code reachability
"""

from dataclasses import dataclass

from cipherqc.core.model.findings import Finding, Reachability, Usage


@dataclass
class RiskScore:
    """Risk score with contributing factors."""

    score: int
    factors: list[str]


# Usage weights (how the crypto is used)
USAGE_WEIGHTS: dict[Usage, int] = {
    Usage.KEY_ESTABLISHMENT: 40,
    Usage.SIGNATURE: 25,
    Usage.ENCRYPTION: 20,
    Usage.HASH: 10,
    Usage.AGILITY_BLOCKER: 10,
}

# Exposure weights
EXPOSURE_WEIGHTS: dict[str, int] = {
    "internet": 20,
    "internal": 10,
    "offline": 5,
}

# Data lifetime weights (years)
LIFETIME_WEIGHTS: list[tuple[int, int]] = [
    (10, 20),  # >10 years: +20
    (5, 12),  # 5-10 years: +12
    (1, 6),  # 1-5 years: +6
    (0, 0),  # <1 year: +0
]

# Reachability multipliers
REACHABILITY_MULTIPLIERS: dict[Reachability, float] = {
    Reachability.PROD: 1.0,
    Reachability.VENDORED: 0.5,
    Reachability.TEST: 0.2,
    Reachability.EXAMPLE: 0.2,
}

# Classically broken algorithms
CLASSICALLY_BROKEN = frozenset({
    "MD5",
    "SHA-1",
    "SHA1",
    "RC4",
    "DES",
    "3DES",
    "TDES",
    "ARC4",
    "ARCFOUR",
})


def calculate_risk_score(
    finding: Finding,
    exposure: str = "internal",
    data_lifetime_years: int = 5,
    policy_deadline_year: int | None = None,
) -> RiskScore:
    """Calculate risk score for a finding.

    Args:
        finding: The finding to score
        exposure: One of "internet", "internal", "offline"
        data_lifetime_years: How long the data needs protection
        policy_deadline_year: Policy deadline year for cert expiry check

    Returns:
        RiskScore with score (0-100) and list of contributing factors
    """
    factors: list[str] = []
    base_score = 0.0

    # Usage weight
    usage_weight = USAGE_WEIGHTS.get(finding.usage, 10)
    base_score += usage_weight
    factors.append(f"usage: {finding.usage.value} (+{usage_weight})")

    # Exposure weight
    exposure_weight = EXPOSURE_WEIGHTS.get(exposure, 10)
    base_score += exposure_weight
    factors.append(f"exposure: {exposure} (+{exposure_weight})")

    # Data lifetime weight
    lifetime_weight = 0
    for threshold, weight in LIFETIME_WEIGHTS:
        if data_lifetime_years > threshold:
            lifetime_weight = weight
            break
    if lifetime_weight > 0:
        base_score += lifetime_weight
        factors.append(f"data_lifetime: >{data_lifetime_years}y (+{lifetime_weight})")

    # Classically broken check
    algorithm = finding.asset.algorithm_name or finding.asset.name
    if algorithm.upper() in CLASSICALLY_BROKEN or finding.asset.is_classically_weak:
        base_score += 15
        factors.append("classically_broken (+15)")

    # Small RSA key check
    if (
        algorithm.upper().startswith("RSA")
        and finding.asset.key_size
        and finding.asset.key_size < 2048
    ):
        base_score += 15
        factors.append(f"weak_key_size: {finding.asset.key_size} bits (+15)")

    # Certificate expiry after deadline check
    if policy_deadline_year and finding.asset.not_after:
        try:
            cert_year = int(finding.asset.not_after[:4])
            if cert_year > policy_deadline_year:
                base_score += 10
                factors.append(f"cert_expires_after_deadline: {cert_year} (+10)")
        except (ValueError, IndexError):
            pass

    # Apply reachability multiplier
    multiplier = REACHABILITY_MULTIPLIERS.get(finding.reachability, 1.0)
    if multiplier < 1.0:
        factors.append(f"reachability: {finding.reachability.value} (×{multiplier})")

    final_score = int(base_score * multiplier)

    # Clamp to 100
    final_score = min(final_score, 100)

    return RiskScore(score=final_score, factors=factors)


def get_severity(score: int) -> str:
    """Get severity label from score."""
    if score >= 80:
        return "Critical"
    if score >= 60:
        return "High"
    if score >= 35:
        return "Medium"
    return "Low"
