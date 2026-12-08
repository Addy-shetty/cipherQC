const steps = [
  {
    num: 1,
    title: 'Ingest',
    desc: 'CipherQC scans your repos: code, config files, certificates, dependencies',
  },
  {
    num: 2,
    title: 'Score',
    desc: 'Each finding is ranked by usage, exposure, data lifetime, and compliance deadlines',
  },
  {
    num: 3,
    title: 'Map',
    desc: 'Findings map to NIST post-quantum algorithms (ML-KEM, ML-DSA)',
  },
  {
    num: 4,
    title: 'Fix',
    desc: 'Deterministic rewrites for config; LLM-drafted patches for code, with tests',
  },
  {
    num: 5,
    title: 'Report',
    desc: 'SARIF for GitHub, CycloneDX CBOM for auditors, PDF for compliance',
  },
];

export function HowItWorks() {
  return (
    <section className="bg-background py-16 px-4" id="how-it-works">
      <div className="max-w-4xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-12 text-center">
          From vulnerable to compliant in 5 steps
        </h2>

        <div className="grid gap-6 md:grid-cols-5">
          {steps.map((step) => (
            <div key={step.num} className="text-center">
              <div className="w-12 h-12 mx-auto mb-4 rounded-full bg-accent text-white flex items-center justify-center font-bold text-lg">
                {step.num}
              </div>
              <h3 className="font-semibold text-foreground mb-2">
                {step.title}
              </h3>
              <p className="text-sm text-text-secondary">{step.desc}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
