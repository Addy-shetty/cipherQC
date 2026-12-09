const milestones = [
  {
    year: '2027',
    date: '1 Jan 2027',
    label: 'CNSA 2.0',
    desc: 'NSS acquisition gate',
    link: 'https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF',
  },
  {
    year: '2028',
    date: '2028',
    label: 'India DST',
    desc: 'Enterprise foundations',
    link: 'https://dst.gov.in/national-quantum-mission',
  },
  {
    year: '2030',
    date: '2030',
    label: 'NIST IR 8547',
    desc: 'Deprecated + EO 14412',
    link: 'https://csrc.nist.gov/pubs/ir/8547/final',
    highlight: true,
  },
  {
    year: '2035',
    date: '2035',
    label: 'NIST',
    desc: 'Disallowed',
    link: 'https://csrc.nist.gov/pubs/ir/8547/final',
  },
];

export function Timeline() {
  const currentYear = new Date().getFullYear();

  return (
    <section className="section" id="timeline">
      <div className="container">
        <div className="text-center mb-12">
          <h2 className="section-heading">The deadlines are real</h2>
          <p className="section-subheading mx-auto">
            Quantum computers will break RSA and ECC. Regulators have set hard timelines.
          </p>
        </div>

        {/* Desktop: Horizontal timeline */}
        <div className="hidden md:block relative">
          {/* Timeline line */}
          <div className="absolute top-8 left-0 right-0 h-px bg-[var(--color-border)]" />

          {/* Today marker */}
          <div className="absolute top-8 left-[8%] -translate-x-1/2 flex flex-col items-center">
            <div className="w-3 h-3 rounded-full bg-[var(--color-accent)] ring-4 ring-[var(--color-accent)]/20" />
            <span className="mt-2 text-xs text-[var(--color-accent)] font-medium">Today ({currentYear})</span>
          </div>

          {/* Milestones */}
          <div className="flex justify-between pt-16 pl-[15%]">
            {milestones.map((m, i) => (
              <a
                key={i}
                href={m.link}
                target="_blank"
                rel="noopener noreferrer"
                className="group flex flex-col items-center text-center max-w-[160px]"
              >
                {/* Dot */}
                <div className="absolute top-8 -translate-y-1/2">
                  <div className={`w-3 h-3 rounded-full ${
                    m.highlight
                      ? 'bg-[var(--color-warning)] ring-4 ring-[var(--color-warning)]/20'
                      : 'bg-[var(--color-bg-tertiary)] border-2 border-[var(--color-text-tertiary)] group-hover:border-[var(--color-accent)]'
                  } transition-colors`} />
                </div>

                {/* Year */}
                <span className={`text-2xl font-display font-semibold mb-1 ${
                  m.highlight ? 'text-[var(--color-warning)]' : 'text-[var(--color-text-primary)]'
                }`}>
                  {m.year}
                </span>

                {/* Label */}
                <span className="text-sm font-medium text-[var(--color-text-primary)] group-hover:text-[var(--color-accent)] transition-colors">
                  {m.label}
                </span>

                {/* Description */}
                <span className="text-xs text-[var(--color-text-tertiary)] mt-1">
                  {m.desc}
                </span>

                {/* Link indicator */}
                <svg className="w-3 h-3 mt-2 text-[var(--color-text-tertiary)] group-hover:text-[var(--color-accent)] transition-colors" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                </svg>
              </a>
            ))}
          </div>
        </div>

        {/* Mobile: Vertical timeline */}
        <div className="md:hidden relative pl-8">
          {/* Timeline line */}
          <div className="absolute top-0 bottom-0 left-3 w-px bg-[var(--color-border)]" />

          {/* Today marker */}
          <div className="relative mb-8">
            <div className="absolute left-[-20px] w-3 h-3 rounded-full bg-[var(--color-accent)] ring-4 ring-[var(--color-accent)]/20" />
            <span className="text-sm text-[var(--color-accent)] font-medium">Today ({currentYear})</span>
          </div>

          {/* Milestones */}
          <div className="space-y-8">
            {milestones.map((m, i) => (
              <a
                key={i}
                href={m.link}
                target="_blank"
                rel="noopener noreferrer"
                className="relative block group"
              >
                {/* Dot */}
                <div className={`absolute left-[-20px] w-3 h-3 rounded-full ${
                  m.highlight
                    ? 'bg-[var(--color-warning)] ring-4 ring-[var(--color-warning)]/20'
                    : 'bg-[var(--color-bg-tertiary)] border-2 border-[var(--color-text-tertiary)]'
                }`} />

                <div>
                  <span className={`text-xl font-display font-semibold ${
                    m.highlight ? 'text-[var(--color-warning)]' : 'text-[var(--color-text-primary)]'
                  }`}>
                    {m.year}
                  </span>
                  <span className="ml-2 text-sm text-[var(--color-text-primary)]">{m.label}</span>
                  <p className="text-sm text-[var(--color-text-tertiary)]">{m.desc}</p>
                </div>
              </a>
            ))}
          </div>
        </div>

        {/* Warning callout */}
        <div className="mt-12 p-5 rounded-xl bg-[var(--color-warning-muted)] border border-[var(--color-warning)]/20">
          <div className="flex items-start gap-4">
            <svg className="w-6 h-6 text-[var(--color-warning)] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
            <div>
              <h4 className="font-medium text-[var(--color-text-primary)] mb-1">Harvest Now, Decrypt Later</h4>
              <p className="text-sm text-[var(--color-text-secondary)]">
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
