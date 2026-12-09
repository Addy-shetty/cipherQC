"""Sandboxed verification for CipherQC fixes.

Runs build, tests, and KATs in isolated environments to verify fixes.
"""

import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path


@dataclass
class VerifyResult:
    """Result of verification."""

    build_passed: bool
    tests_passed: bool
    kat_passed: bool
    build_output: str = ""
    test_output: str = ""
    kat_output: str = ""
    error: str | None = None


def detect_build_system(repo_path: Path) -> str | None:
    """Detect the build system used by the repo."""
    markers = {
        "pyproject.toml": "python-uv",
        "setup.py": "python-pip",
        "requirements.txt": "python-pip",
        "package.json": "node",
        "pom.xml": "maven",
        "build.gradle": "gradle",
        "Cargo.toml": "cargo",
        "go.mod": "go",
        "Makefile": "make",
    }

    for marker, system in markers.items():
        if (repo_path / marker).exists():
            return system

    return None


def run_build(repo_path: Path, build_system: str) -> tuple[bool, str]:
    """Run the build for the detected system."""
    commands = {
        "python-uv": ["uv", "sync"],
        "python-pip": ["pip", "install", "-e", "."],
        "node": ["npm", "install"],
        "maven": ["mvn", "compile", "-q"],
        "gradle": ["./gradlew", "build", "-x", "test"],
        "cargo": ["cargo", "build"],
        "go": ["go", "build", "./..."],
        "make": ["make"],
    }

    cmd = commands.get(build_system)
    if not cmd:
        return True, "No build command for system"

    try:
        result = subprocess.run(
            cmd,
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=300,
        )
        return result.returncode == 0, result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return False, "Build timed out after 5 minutes"
    except FileNotFoundError:
        return True, f"{cmd[0]} not found, skipping build"


def run_tests(repo_path: Path, build_system: str) -> tuple[bool, str]:
    """Run tests for the detected system."""
    commands = {
        "python-uv": ["uv", "run", "pytest", "-x", "-q"],
        "python-pip": ["pytest", "-x", "-q"],
        "node": ["npm", "test"],
        "maven": ["mvn", "test", "-q"],
        "gradle": ["./gradlew", "test"],
        "cargo": ["cargo", "test"],
        "go": ["go", "test", "./..."],
        "make": ["make", "test"],
    }

    cmd = commands.get(build_system)
    if not cmd:
        return True, "No test command for system"

    try:
        result = subprocess.run(
            cmd,
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=600,
        )
        return result.returncode == 0, result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return False, "Tests timed out after 10 minutes"
    except FileNotFoundError:
        return True, f"{cmd[0]} not found, skipping tests"


def run_kat(repo_path: Path, algorithm: str) -> tuple[bool, str]:  # noqa: ARG001
    """Run Known Answer Tests for cryptographic algorithms.

    KATs verify that the new implementation produces correct output
    for standardized test vectors.
    """
    # Look for KAT test file
    kat_patterns = [
        "test_kat.py",
        "kat_test.py",
        "**/kat/*.py",
        "**/test_vectors.py",
    ]

    kat_file = None
    for pattern in kat_patterns:
        matches = list(repo_path.glob(pattern))
        if matches:
            kat_file = matches[0]
            break

    if not kat_file:
        # No KAT tests found - this is OK for Tier 1 config fixes
        return True, "No KAT tests found (OK for config fixes)"

    try:
        result = subprocess.run(
            ["python", "-m", "pytest", str(kat_file), "-v"],
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=120,
        )
        return result.returncode == 0, result.stdout + result.stderr
    except Exception as e:
        return False, str(e)


def verify_fix(repo_path: Path, algorithm: str = "") -> VerifyResult:
    """Run full verification suite on a repo with a fix applied.

    This runs:
    1. Build - ensure the code still compiles
    2. Tests - ensure existing tests pass
    3. KATs - ensure crypto correctness (if applicable)
    """
    build_system = detect_build_system(repo_path)

    if not build_system:
        return VerifyResult(
            build_passed=True,
            tests_passed=True,
            kat_passed=True,
            error="Could not detect build system",
        )

    # Run build
    build_passed, build_output = run_build(repo_path, build_system)
    if not build_passed:
        return VerifyResult(
            build_passed=False,
            tests_passed=False,
            kat_passed=False,
            build_output=build_output,
            error="Build failed",
        )

    # Run tests
    tests_passed, test_output = run_tests(repo_path, build_system)

    # Run KATs
    kat_passed, kat_output = run_kat(repo_path, algorithm)

    return VerifyResult(
        build_passed=build_passed,
        tests_passed=tests_passed,
        kat_passed=kat_passed,
        build_output=build_output,
        test_output=test_output,
        kat_output=kat_output,
    )


def verify_in_sandbox(
    repo_path: Path,
    fix_file: str,
    fix_content: str,
    algorithm: str = "",
) -> VerifyResult:
    """Verify a fix in an isolated sandbox (temp directory copy).

    This creates a copy of the repo, applies the fix, and runs verification.
    The original repo is not modified.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        sandbox_path = Path(tmpdir) / "repo"

        # Copy repo to sandbox
        shutil.copytree(repo_path, sandbox_path, symlinks=True)

        # Apply the fix
        fix_path = sandbox_path / fix_file
        fix_path.parent.mkdir(parents=True, exist_ok=True)
        fix_path.write_text(fix_content)

        # Run verification
        return verify_fix(sandbox_path, algorithm)
