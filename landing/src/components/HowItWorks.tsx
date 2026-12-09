export function HowItWorks() {
  return (
    <section className="section" id="how-it-works">
      <div className="container">
        <div className="mb-12">
          <h2 className="section-heading">How it works</h2>
          <p className="section-subheading">
            From vulnerable to compliant in five steps.
          </p>
        </div>

        {/* Bento grid - asymmetric layout */}
        <div className="grid md:grid-cols-3 gap-4">
          {/* Ingest - larger */}
          <div className="card p-6 md:row-span-2">
            <div className="flex items-center gap-2 mb-4">
              <span className="flex items-center justify-center w-7 h-7 rounded-full bg-[var(--color-accent-muted)] text-[var(--color-accent)] text-sm font-semibold">1</span>
              <h3 className="font-medium text-[var(--color-text-primary)]">Ingest</h3>
            </div>
            <p className="text-sm text-[var(--color-text-secondary)] mb-6">
              CipherQC scans code, config files, certificates, and dependencies. Output: a CycloneDX 1.6 CBOM.
            </p>
            {/* Mini visual: CBOM JSON snippet */}
            <div className="code-block p-3 text-xs">
              <pre className="text-[var(--color-text-tertiary)]">{`{
  "bomFormat": "CycloneDX",
  "specVersion": "1.6",
  "components": [{
    "type": "cryptographic-asset",
    "name": "RSA-2048",
    "cryptoProperties": {
      "assetType": "algorithm",
      "algorithmProperties": {
        "primitive": "pke"
      }
    }
  }]
}`}</pre>
            </div>
          </div>

          {/* Score */}
          <div className="card p-6">
            <div className="flex items-center gap-2 mb-4">
              <span className="flex items-center justify-center w-7 h-7 rounded-full bg-[var(--color-accent-muted)] text-[var(--color-accent)] text-sm font-semibold">2</span>
              <h3 className="font-medium text-[var(--color-text-primary)]">Score</h3>
            </div>
            <p className="text-sm text-[var(--color-text-secondary)] mb-4">
              Each finding is ranked by usage, exposure, data lifetime, and compliance deadlines.
            </p>
            {/* Mini visual: Risk chip + factors */}
            <div className="space-y-2">
              <div className="flex items-center justify-between p-3 rounded-lg bg-[var(--color-bg-tertiary)]">
                <div className="flex items-center gap-2">
                  <span className="w-2 h-2 rounded-full bg-[var(--color-critical)]"></span>
                  <span className="text-sm">RSA-2048 key exchange</span>
                </div>
                <span className="font-mono text-sm text-[var(--color-critical)]">94</span>
              </div>
              <div className="text-xs text-[var(--color-text-tertiary)] flex flex-wrap gap-2">
                <span>+40 key_establishment</span>
                <span>+20 internet-facing</span>
                <span>+20 &gt;10y lifetime</span>
              </div>
            </div>
          </div>

          {/* Map */}
          <div className="card p-6">
            <div className="flex items-center gap-2 mb-4">
              <span className="flex items-center justify-center w-7 h-7 rounded-full bg-[var(--color-accent-muted)] text-[var(--color-accent)] text-sm font-semibold">3</span>
              <h3 className="font-medium text-[var(--color-text-primary)]">Map</h3>
            </div>
            <p className="text-sm text-[var(--color-text-secondary)] mb-4">
              Findings map to NIST post-quantum algorithms.
            </p>
            {/* Mini visual: RSA → ML-KEM arrow */}
            <div className="flex items-center justify-center gap-4 p-4 rounded-lg bg-[var(--color-bg-tertiary)]">
              <div className="text-center">
                <span className="text-xs text-[var(--color-text-tertiary)]">Classical</span>
                <div className="mt-1 px-3 py-1.5 rounded bg-[var(--color-critical)]/10 text-[var(--color-critical)] text-sm font-mono">
                  RSA-2048
                </div>
              </div>
              <svg className="w-6 h-6 text-[var(--color-accent)]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14 5l7 7m0 0l-7 7m7-7H3" />
              </svg>
              <div className="text-center">
                <span className="text-xs text-[var(--color-text-tertiary)]">Post-quantum</span>
                <div className="mt-1 px-3 py-1.5 rounded bg-[var(--color-accent-muted)] text-[var(--color-accent)] text-sm font-mono">
                  ML-KEM-768
                </div>
              </div>
            </div>
          </div>

          {/* Fix PR */}
          <div className="card p-6">
            <div className="flex items-center gap-2 mb-4">
              <span className="flex items-center justify-center w-7 h-7 rounded-full bg-[var(--color-accent-muted)] text-[var(--color-accent)] text-sm font-semibold">4</span>
              <h3 className="font-medium text-[var(--color-text-primary)]">Fix</h3>
            </div>
            <p className="text-sm text-[var(--color-text-secondary)] mb-4">
              Deterministic rewrites for config; LLM-drafted patches for code, with tests.
            </p>
            {/* Mini visual: PR card with checks */}
            <div className="p-3 rounded-lg bg-[var(--color-bg-tertiary)] border border-[var(--color-border)]">
              <div className="flex items-center gap-2 mb-2">
                <svg className="w-4 h-4 text-[var(--color-accent)]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
                </svg>
                <span className="text-xs text-[var(--color-text-primary)]">#127 Migrate to ML-KEM</span>
              </div>
              <div className="flex gap-3 text-xs">
                <span className="text-[var(--color-safe)]">✓ CI</span>
                <span className="text-[var(--color-safe)]">✓ Tests</span>
                <span className="text-[var(--color-safe)]">✓ KAT</span>
              </div>
            </div>
          </div>

          {/* Report */}
          <div className="card p-6">
            <div className="flex items-center gap-2 mb-4">
              <span className="flex items-center justify-center w-7 h-7 rounded-full bg-[var(--color-accent-muted)] text-[var(--color-accent)] text-sm font-semibold">5</span>
              <h3 className="font-medium text-[var(--color-text-primary)]">Report</h3>
            </div>
            <p className="text-sm text-[var(--color-text-secondary)] mb-4">
              SARIF for GitHub, CycloneDX CBOM for auditors, PDF for compliance.
            </p>
            {/* Mini visual: Readiness ring */}
            <div className="flex items-center gap-4">
              <div className="relative w-16 h-16">
                <svg className="w-16 h-16 -rotate-90" viewBox="0 0 36 36">
                  <circle cx="18" cy="18" r="15" fill="none" stroke="var(--color-bg-tertiary)" strokeWidth="3"/>
                  <circle cx="18" cy="18" r="15" fill="none" stroke="var(--color-accent)" strokeWidth="3" strokeDasharray="72, 100" strokeLinecap="round"/>
                </svg>
                <span className="absolute inset-0 flex items-center justify-center text-sm font-semibold text-[var(--color-accent)]">72%</span>
              </div>
              <div className="text-xs text-[var(--color-text-tertiary)]">
                <div className="flex gap-2 mb-1">
                  <button className="px-2 py-1 rounded bg-[var(--color-bg-tertiary)] hover:bg-[var(--color-accent-muted)] transition-colors">PDF</button>
                  <button className="px-2 py-1 rounded bg-[var(--color-bg-tertiary)] hover:bg-[var(--color-accent-muted)] transition-colors">CBOM</button>
                </div>
                <span>PQC readiness</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
