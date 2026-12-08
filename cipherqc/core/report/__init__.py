"""Report generation for CipherQC.

Outputs: SARIF 2.1.0, CycloneDX 1.6 CBOM, PDF compliance reports.
"""

from cipherqc.core.report.sarif import to_sarif, write_sarif

__all__ = ["to_sarif", "write_sarif"]
