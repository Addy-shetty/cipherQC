export function WhoItsFor() {
  return (
    <section className="bg-bg-secondary py-16 px-4" id="who-its-for">
      <div className="max-w-4xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-12 text-center">
          Built for security teams and developers
        </h2>

        <div className="grid md:grid-cols-2 gap-8">
          <div className="bg-background p-6 rounded-xl border">
            <h3 className="font-semibold text-lg text-foreground mb-4">
              Security leads at banks and NBFCs
            </h3>
            <ul className="space-y-3 text-text-secondary">
              <li className="flex items-start gap-2">
                <span className="text-safe mt-1">✓</span>
                Track quantum readiness across hundreds of repos
              </li>
              <li className="flex items-start gap-2">
                <span className="text-safe mt-1">✓</span>
                Meet CERT-In CBOM requirements
              </li>
              <li className="flex items-start gap-2">
                <span className="text-safe mt-1">✓</span>
                Export compliance reports for auditors
              </li>
            </ul>
          </div>

          <div className="bg-background p-6 rounded-xl border">
            <h3 className="font-semibold text-lg text-foreground mb-4">
              Engineering at software vendors and fintechs
            </h3>
            <ul className="space-y-3 text-text-secondary">
              <li className="flex items-start gap-2">
                <span className="text-safe mt-1">✓</span>
                Get fix PRs that don&apos;t break builds
              </li>
              <li className="flex items-start gap-2">
                <span className="text-safe mt-1">✓</span>
                Understand why each change is needed
              </li>
              <li className="flex items-start gap-2">
                <span className="text-safe mt-1">✓</span>
                Ship PQC migration without becoming crypto experts
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>
  );
}
