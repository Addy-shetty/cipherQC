"""Tests for Location and Evidence models."""

from cipherqc.core.model.location import Evidence, Location


class TestLocation:
    """Test Location model."""

    def test_display_with_column(self) -> None:
        """Test display format with column."""
        loc = Location(file_path="src/crypto/keys.java", line=47, column=12)
        assert loc.display == "src/crypto/keys.java:47:12"

    def test_display_without_column(self) -> None:
        """Test display format without column."""
        loc = Location(file_path="src/crypto/keys.java", line=47)
        assert loc.display == "src/crypto/keys.java:47"

    def test_location_is_frozen(self) -> None:
        """Test that locations are immutable."""
        import pytest
        from pydantic import ValidationError

        loc = Location(file_path="src/crypto/keys.java", line=47)
        with pytest.raises(ValidationError):
            loc.line = 48  # type: ignore[misc]


class TestEvidence:
    """Test Evidence model."""

    def test_create_evidence(self) -> None:
        """Test creating evidence with computed hash."""
        evidence = Evidence.create(
            snippet="Cipher.getInstance('RSA')",
            tool="opengrep",
            tool_version="1.0.0",
            rule_id="java-rsa",
        )

        assert evidence.snippet == "Cipher.getInstance('RSA')"
        assert evidence.tool == "opengrep"
        assert len(evidence.snippet_hash) == 64  # SHA-256 hex
        assert not evidence.is_redacted

    def test_redacted_evidence(self) -> None:
        """SEC-002: Private keys redacted in evidence."""
        evidence = Evidence.create(
            snippet="-----BEGIN RSA PRIVATE KEY-----\nMIIE...",
            tool="certs-scanner",
            redact=True,
        )

        assert evidence.is_redacted
        assert "PRIVATE KEY" not in evidence.snippet
        assert "REDACTED" in evidence.snippet
        # Hash is still computed from original for fingerprinting
        assert len(evidence.snippet_hash) == 64

    def test_normalized_hash_stability(self) -> None:
        """Hash is stable across whitespace variations."""
        evidence1 = Evidence.create(
            snippet="  foo()  ",
            tool="test",
        )
        evidence2 = Evidence.create(
            snippet="foo()",
            tool="test",
        )

        assert evidence1.snippet_hash == evidence2.snippet_hash

    def test_multiline_normalization(self) -> None:
        """Hash handles multiline snippets."""
        evidence1 = Evidence.create(
            snippet="line1\n  line2\n  line3",
            tool="test",
        )
        evidence2 = Evidence.create(
            snippet="  line1  \nline2\n  line3  ",
            tool="test",
        )

        assert evidence1.snippet_hash == evidence2.snippet_hash
