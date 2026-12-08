const tiers = [
  {
    name: 'Free',
    price: '$0',
    features: ['Public repos', 'Detection only'],
  },
  {
    name: 'Pro',
    price: 'Coming soon',
    features: ['Private repos', 'Tier 1 fixes', 'Dashboard'],
  },
  {
    name: 'Team',
    price: 'Coming soon',
    features: ['Tier 2 fixes', 'Compliance reports', 'Priority support'],
  },
  {
    name: 'Enterprise',
    price: 'Contact us',
    features: ['SSO', 'On-prem deployment', 'Audit log', 'SLA'],
  },
];

export function Pricing() {
  return (
    <section className="bg-background py-16 px-4" id="pricing">
      <div className="max-w-4xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-12 text-center">
          Start free, scale as you grow
        </h2>

        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          {tiers.map((tier) => (
            <div
              key={tier.name}
              className="p-6 rounded-xl border bg-bg-secondary flex flex-col"
            >
              <h3 className="font-semibold text-lg text-foreground">
                {tier.name}
              </h3>
              <p className="text-2xl font-bold text-foreground mt-2 mb-4">
                {tier.price}
              </p>
              <ul className="space-y-2 text-sm text-text-secondary flex-1">
                {tier.features.map((f) => (
                  <li key={f} className="flex items-start gap-2">
                    <span className="text-safe">✓</span>
                    {f}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
