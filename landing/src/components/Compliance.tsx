const profiles = [
  {
    name: 'NIST IR 8547',
    desc: 'US federal transition timeline',
  },
  {
    name: 'CNSA 2.0',
    desc: 'NSS/DoD requirements',
    soon: true,
  },
  {
    name: 'EU Roadmap',
    desc: 'European Commission recommendations',
    soon: true,
  },
  {
    name: 'India DST',
    desc: 'CERT-In CBOM, enterprise deadlines',
  },
];

export function Compliance() {
  return (
    <section className="bg-bg-secondary py-16 px-4" id="compliance">
      <div className="max-w-4xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-12 text-center">
          One tool, multiple standards
        </h2>

        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          {profiles.map((profile) => (
            <div
              key={profile.name}
              className="p-4 rounded-lg border bg-background text-center"
            >
              <h3 className="font-semibold text-foreground mb-1">
                {profile.name}
              </h3>
              <p className="text-sm text-text-secondary">{profile.desc}</p>
              {profile.soon && (
                <span className="inline-block mt-2 text-xs text-warning">
                  coming soon
                </span>
              )}
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
