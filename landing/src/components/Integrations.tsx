const integrations = [
  {
    name: 'GitHub',
    desc: 'App installs in seconds, scans PRs, uploads SARIF',
  },
  {
    name: 'CLI',
    desc: 'cipherqc scan runs offline in any CI pipeline',
    mono: true,
  },
  {
    name: 'MCP',
    desc: 'AI coding agents (Claude Code, Cursor) can scan and fix while you edit',
  },
  {
    name: 'SonarQube',
    desc: 'Import findings via generic issue import',
    soon: true,
  },
  {
    name: 'CycloneDX',
    desc: 'Standard CBOM output for your existing toolchain',
  },
];

export function Integrations() {
  return (
    <section className="bg-background py-16 px-4" id="integrations">
      <div className="max-w-4xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-12 text-center">
          Works where you work
        </h2>

        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
          {integrations.map((item) => (
            <div
              key={item.name}
              className="p-4 rounded-lg border bg-bg-secondary"
            >
              <h3 className="font-semibold text-foreground mb-1">
                {item.name}
                {item.soon && (
                  <span className="ml-2 text-xs text-warning font-normal">
                    coming soon
                  </span>
                )}
              </h3>
              <p
                className={`text-sm text-text-secondary ${item.mono ? 'font-mono' : ''}`}
              >
                {item.desc}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
