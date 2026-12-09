const integrations = [
  { name: 'GitHub', desc: 'Install in seconds, scans PRs, uploads SARIF' },
  { name: 'CLI', desc: 'cipherqc scan runs offline in any CI', mono: true },
  { name: 'MCP Server', desc: 'AI agents scan and fix while you code' },
  { name: 'SonarQube', desc: 'Import via generic issue format', soon: true },
  { name: 'CycloneDX', desc: 'Standard CBOM output for your toolchain' },
];

export function Integrations() {
  return (
    <section className="section" id="integrations">
      <div className="container">
        <div className="mb-12">
          <h2 className="section-heading">Integrations</h2>
          <p className="section-subheading">
            Works where you work. No new tools to learn.
          </p>
        </div>

        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-5">
          {integrations.map((item) => (
            <div key={item.name} className="card p-5">
              <h3 className="font-medium text-[var(--color-text-primary)] mb-1 flex items-center gap-2">
                {item.name}
                {item.soon && (
                  <span className="text-xs px-2 py-0.5 rounded bg-[var(--color-warning-muted)] text-[var(--color-warning)]">
                    soon
                  </span>
                )}
              </h3>
              <p className={`text-sm text-[var(--color-text-secondary)] ${item.mono ? 'font-mono' : ''}`}>
                {item.desc}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
