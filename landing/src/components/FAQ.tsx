const faqs = [
  {
    q: 'Does CipherQC implement post-quantum algorithms?',
    a: 'No. CipherQC detects vulnerable crypto and generates fixes that call vetted library APIs (JDK 24, BouncyCastle, OpenSSL 3.5+, Go 1.24+). We never implement cryptographic primitives.',
  },
  {
    q: 'Which languages are supported?',
    a: 'Java, Python, Go, JavaScript/TypeScript, C#, C/C++, Rust, Ruby, PHP, plus config files (nginx, OpenSSH, Terraform) and certificates.',
  },
  {
    q: 'What if a fix can't be automated?',
    a: 'CipherQC generates a migration plan as a GitHub issue with steps, blast radius, and owner assignments.',
  },
  {
    q: 'Is my code sent to the cloud?',
    a: 'The CLI works fully offline. The GitHub App clones repos into ephemeral containers that are deleted after each scan. Enterprise tier includes on-prem deployment.',
  },
  {
    q: 'How do I get started?',
    a: 'Install the GitHub App on your org, or run cipherqc scan . locally.',
  },
];

export function FAQ() {
  return (
    <section className="bg-bg-secondary py-16 px-4" id="faq">
      <div className="max-w-2xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-12 text-center">
          Frequently asked questions
        </h2>

        <div className="space-y-6">
          {faqs.map((faq, i) => (
            <div key={i} className="border-b pb-6">
              <h3 className="font-semibold text-foreground mb-2">{faq.q}</h3>
              <p className="text-text-secondary">{faq.a}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
