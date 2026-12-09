const tiers = [
  {
    name: 'Free',
    price: '$0',
    desc: 'For public repos',
    features: ['Unlimited public repos', 'Full detection', 'SARIF output', 'Community support'],
    cta: 'Get started',
    highlight: false,
  },
  {
    name: 'Team',
    price: '[PRICE]',
    desc: 'For private repos',
    features: ['Private repos', 'Tier 1 & 2 fix PRs', 'Compliance reports', 'Dashboard', 'Priority support'],
    cta: 'Join waitlist',
    highlight: true,
  },
  {
    name: 'Enterprise',
    price: 'Custom',
    desc: 'For regulated industries',
    features: ['SSO / SAML', 'On-prem deployment', 'Readiness assessment', 'Audit log', 'Custom SLA'],
    cta: 'Contact sales',
    highlight: false,
  },
];

export function Pricing() {
  return (
    <section className="section" id="pricing">
      <div className="container">
        <div className="mb-12">
          <h2 className="section-heading">Pricing</h2>
          <p className="section-subheading">
            Free for open source. Transparent pricing for everyone else.
          </p>
        </div>

        <div className="grid gap-6 md:grid-cols-3 max-w-4xl mx-auto">
          {tiers.map((tier) => (
            <div
              key={tier.name}
              className={`relative p-6 rounded-xl flex flex-col ${
                tier.highlight
                  ? 'bg-[var(--color-accent-muted)] border-2 border-[var(--color-accent)]'
                  : 'card'
              }`}
            >
              {tier.highlight && (
                <div className="absolute -top-3 left-1/2 -translate-x-1/2 px-3 py-1 rounded-full bg-[var(--color-accent)] text-[var(--color-bg-primary)] text-xs font-semibold">
                  Recommended
                </div>
              )}

              <h3 className="font-semibold text-lg text-[var(--color-text-primary)]">
                {tier.name}
              </h3>
              <p className="text-sm text-[var(--color-text-tertiary)] mb-4">
                {tier.desc}
              </p>

              <div className="mb-6">
                <span className="text-3xl font-bold text-[var(--color-text-primary)]">
                  {tier.price}
                </span>
              </div>

              <ul className="space-y-3 text-sm flex-1 mb-6">
                {tier.features.map((f) => (
                  <li key={f} className="flex items-start gap-2 text-[var(--color-text-secondary)]">
                    <svg className="w-5 h-5 text-[var(--color-accent)] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                    </svg>
                    {f}
                  </li>
                ))}
              </ul>

              <a
                href={tier.name === 'Enterprise' ? 'mailto:sales@cipherqc.dev' : '#hero'}
                className={`btn w-full justify-center ${tier.highlight ? 'btn-primary' : 'btn-secondary'}`}
              >
                {tier.cta}
              </a>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
