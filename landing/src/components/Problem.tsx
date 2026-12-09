const deadlines = [
  {
    org: 'NIST IR 8547',
    date: '2030 / 2035',
    status: 'final',
    desc: 'Deprecated after 2030, disallowed after 2035',
    link: 'https://csrc.nist.gov/pubs/ir/8547/final',
  },
  {
    org: 'NSA CNSA 2.0',
    date: 'Jan 2027',
    status: 'active',
    desc: 'NSS software/firmware must use approved PQC',
    link: 'https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF',
  },
  {
    org: 'India DST',
    date: '2028–2033',
    status: 'active',
    desc: 'Enterprise foundations by 2028, complete by 2033',
    link: 'https://dst.gov.in/national-quantum-mission',
  },
  {
    org: 'EU Roadmap',
    date: '2030 / 2035',
    status: 'draft',
    desc: 'High-risk by 2030, all systems by 2035',
    link: 'https://www.enisa.europa.eu/publications/post-quantum-cryptography-current-state-and-quantum-mitigation',
  },
];

export function Problem() {
  return (
    <section className="relative py-24 px-4" id="problem">
      <div className="max-w-6xl mx-auto">
        {/* Section header */}
        <div className="text-center mb-16">
          <p className="text-[var(--color-accent)] font-mono text-sm mb-4 tracking-wider uppercase">
            The Quantum Threat
          </p>
          <h2 className="text-3xl md:text-4xl lg:text-5xl font-bold text-[var(--color-text-primary)] mb-6">
            The clock is ticking
          </h2>
          <p className="text-lg text-[var(--color-text-secondary)] max-w-2xl mx-auto">
            Quantum computers will break RSA, ECC, and other public-key cryptography.
            Regulators are setting hard deadlines. The migration takes years.
          </p>
        </div>

        {/* Deadline cards */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4">
          {deadlines.map((d, i) => (
            <a
              key={i}
              href={d.link}
              target="_blank"
              rel="noopener noreferrer"
              className="card p-6 group cursor-pointer"
            >
              <div className="flex items-start justify-between mb-4">
                <span className="text-xs font-mono px-2 py-1 rounded bg-[var(--color-bg-tertiary)] text-[var(--color-text-tertiary)]">
                  {d.status}
                </span>
                <svg
                  className="w-4 h-4 text-[var(--color-text-tertiary)] group-hover:text-[var(--color-accent)] transition-colors"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                </svg>
              </div>

              <h3 className="text-[var(--color-text-primary)] font-semibold mb-1">
                {d.org}
              </h3>
              <p className="text-2xl font-bold text-gradient mb-3">
                {d.date}
              </p>
              <p className="text-sm text-[var(--color-text-tertiary)]">
                {d.desc}
              </p>
            </a>
          ))}
        </div>

        {/* Warning callout */}
        <div className="mt-12 card p-6 border-l-4 border-l-[var(--color-warning)]">
          <div className="flex items-start gap-4">
            <div className="p-2 rounded-lg bg-[rgba(251,191,36,0.1)]">
              <svg className="w-6 h-6 text-[var(--color-warning)]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
            </div>
            <div>
              <h4 className="text-[var(--color-text-primary)] font-semibold mb-1">
                Harvest Now, Decrypt Later
              </h4>
              <p className="text-[var(--color-text-secondary)] text-sm">
                Adversaries are already collecting encrypted data to decrypt when quantum computers arrive.
                Data with long-term value—financial records, health data, state secrets—needs protection today.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
