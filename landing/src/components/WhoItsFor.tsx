export function WhoItsFor() {
  return (
    <section className="section" id="who-its-for">
      <div className="container">
        <div className="mb-12">
          <h2 className="section-heading">Who it&apos;s for</h2>
          <p className="section-subheading">
            Built for security teams and developers at regulated organizations.
          </p>
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          {/* Banks & Regulated */}
          <div className="card p-8">
            <h3 className="text-xl font-display font-semibold text-[var(--color-text-primary)] mb-2">
              Banks, NBFCs and regulated entities
            </h3>
            <p className="text-sm text-[var(--color-text-tertiary)] mb-6">
              Meet CERT-In, RBI, and SEBI expectations with evidence auditors accept.
            </p>

            <ul className="space-y-4 mb-8">
              <li className="flex items-start gap-3">
                <svg className="w-5 h-5 text-[var(--color-accent)] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span className="text-[var(--color-text-secondary)]">Track quantum readiness across hundreds of repos</span>
              </li>
              <li className="flex items-start gap-3">
                <svg className="w-5 h-5 text-[var(--color-accent)] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span className="text-[var(--color-text-secondary)]">Generate CERT-In CBOM reports on demand</span>
              </li>
              <li className="flex items-start gap-3">
                <svg className="w-5 h-5 text-[var(--color-accent)] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span className="text-[var(--color-text-secondary)]">Track third-party vendor PQC status</span>
              </li>
            </ul>

            <a href="#pricing" className="btn btn-secondary">
              Book assessment →
            </a>
          </div>

          {/* Software vendors */}
          <div className="card p-8">
            <h3 className="text-xl font-display font-semibold text-[var(--color-text-primary)] mb-2">
              Software vendors and fintechs
            </h3>
            <p className="text-sm text-[var(--color-text-tertiary)] mb-6">
              Ship PQC migration without becoming crypto experts.
            </p>

            <ul className="space-y-4 mb-8">
              <li className="flex items-start gap-3">
                <svg className="w-5 h-5 text-[var(--color-accent)] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span className="text-[var(--color-text-secondary)]">Get fix PRs that pass your CI pipeline</span>
              </li>
              <li className="flex items-start gap-3">
                <svg className="w-5 h-5 text-[var(--color-accent)] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span className="text-[var(--color-text-secondary)]">Generate CBOMs your enterprise customers need</span>
              </li>
              <li className="flex items-start gap-3">
                <svg className="w-5 h-5 text-[var(--color-accent)] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span className="text-[var(--color-text-secondary)]">Understand why each change is needed</span>
              </li>
            </ul>

            <a href="#hero" className="btn btn-primary">
              Join waitlist →
            </a>
          </div>
        </div>
      </div>
    </section>
  );
}
