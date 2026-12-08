"""Tests for Finding model.

Test IDs from docs/TEST-PLAN.md
"""

from cipherqc.core.model.assets import AssetType, CryptoAsset, Primitive
from cipherqc.core.model.findings import (
    Finding,
    FindingStatus,
    FixTier,
    Layer,
    Reachability,
    Usage,
)
from cipherqc.core.model.location import Evidence, Location


class TestFinding:
    """Test Finding model."""

    def _make_finding(
        self,
        risk_score: int = 50,
        reachability: Reachability = Reachability.PROD,
        snippet: str = "Cipher.getInstance('RSA')",
    ) -> Finding:
        """Create a test finding."""
        asset = CryptoAsset(
            id="asset-001",
            asset_type=AssetType.ALGORITHM,
            name="RSA-2048",
            algorithm_name="RSA",
            primitive=Primitive.KEY_TRANSPORT,
            key_size=2048,
        )

        location = Location(
            file_path="src/crypto/keys.java",
            line=47,
            column=12,
        )

        evidence = Evidence.create(
            snippet=snippet,
            tool="opengrep",
            tool_version="1.0.0",
            rule_id="java-rsa-keygen",
        )

        return Finding(
            id="finding-001",
            scan_id="scan-001",
            asset=asset,
            location=location,
            evidence=evidence,
            layer=Layer.CODE,
            usage=Usage.KEY_ESTABLISHMENT,
            reachability=reachability,
            rule_id="java-rsa-keygen",
            risk_score=risk_score,
            risk_factors=["usage: key_establishment (+40)", "exposure: internal (+10)"],
        )

    def test_severity_critical(self) -> None:
        """Test Critical severity (score >= 80)."""
        finding = self._make_finding(risk_score=92)
        assert finding.severity == "Critical"

    def test_severity_high(self) -> None:
        """Test High severity (60-79)."""
        finding = self._make_finding(risk_score=72)
        assert finding.severity == "High"

    def test_severity_medium(self) -> None:
        """Test Medium severity (35-59)."""
        finding = self._make_finding(risk_score=45)
        assert finding.severity == "Medium"

    def test_severity_low(self) -> None:
        """Test Low severity (<35)."""
        finding = self._make_finding(risk_score=20)
        assert finding.severity == "Low"

    def test_fingerprint_stable(self) -> None:
        """OUT-003: Fingerprint stable across line shifts."""
        finding1 = self._make_finding(snippet="Cipher.getInstance('RSA')")
        finding2 = self._make_finding(snippet="  Cipher.getInstance('RSA')  ")

        # Fingerprints should match despite whitespace differences
        assert finding1.fingerprint == finding2.fingerprint

    def test_fingerprint_different_snippets(self) -> None:
        """Different snippets produce different fingerprints."""
        finding1 = self._make_finding(snippet="Cipher.getInstance('RSA')")
        finding2 = self._make_finding(snippet="Cipher.getInstance('DES')")

        assert finding1.fingerprint != finding2.fingerprint

    def test_fix_tier_assignment(self) -> None:
        """Test fix tier assignment."""
        finding = self._make_finding()
        assert finding.fix_tier is None

        # Create new finding with fix tier
        finding_with_tier = Finding(
            **{**finding.model_dump(), "id": "finding-002", "fix_tier": FixTier.T1}
        )
        assert finding_with_tier.fix_tier == FixTier.T1

    def test_status_lifecycle(self) -> None:
        """Test finding status values."""
        statuses = [
            FindingStatus.OPEN,
            FindingStatus.FIX_DRAFTED,
            FindingStatus.TESTS_PASSED,
            FindingStatus.IN_REVIEW,
            FindingStatus.MERGED,
        ]

        for status in statuses:
            finding = Finding(
                **{**self._make_finding().model_dump(), "id": f"finding-{status}", "status": status}
            )
            assert finding.status == status

    def test_reachability_values(self) -> None:
        """RISK-004, RISK-005: Test reachability classifications."""
        for reachability in [
            Reachability.PROD,
            Reachability.TEST,
            Reachability.EXAMPLE,
            Reachability.VENDORED,
        ]:
            finding = self._make_finding(reachability=reachability)
            assert finding.reachability == reachability
