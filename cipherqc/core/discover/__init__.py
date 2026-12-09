"""Discovery adapters for CipherQC.

Adapters that ingest crypto usage from various sources into a unified CBOM.
"""

from cipherqc.core.discover.certs import scan_certs
from cipherqc.core.discover.config import scan_configs
from cipherqc.core.discover.deps import scan_deps
from cipherqc.core.discover.opengrep import run_opengrep
from cipherqc.core.discover.scanner import ScanResult, scan

__all__ = ["ScanResult", "run_opengrep", "scan", "scan_configs", "scan_certs", "scan_deps"]
