"""Discovery adapters for CipherQC.

Adapters that ingest crypto usage from various sources into a unified CBOM.
"""

from cipherqc.core.discover.opengrep import run_opengrep
from cipherqc.core.discover.scanner import ScanResult, scan

__all__ = ["ScanResult", "run_opengrep", "scan"]
