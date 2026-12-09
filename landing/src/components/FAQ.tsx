'use client';

import { useState } from 'react';

const faqs = [
  {
    q: 'Is this a scanner or a fixer?',
    a: 'Both. CipherQC detects quantum-vulnerable cryptography across your codebase, then generates tested pull requests that migrate to post-quantum algorithms. Tier 1 fixes are deterministic rewrites; Tier 2 uses LLMs with human review; Tier 3 produces migration plans for complex cases.',
  },
  {
    q: 'Does it support hybrid TLS?',
    a: 'Yes. CipherQC can generate fixes that use hybrid key exchange (classical + PQC) for defense in depth during the transition period. The specific hybrid schemes depend on your compliance profile and library support.',
  },
  {
    q: 'Where does my code go?',
    a: 'The CLI works fully offline—nothing leaves your machine. The GitHub App clones repos into ephemeral, air-gapped containers that are deleted after each scan. No source code is stored. Enterprise tier includes on-prem deployment.',
  },
  {
    q: 'Is on-prem available?',
    a: 'Yes, for Enterprise customers. The on-prem deployment runs in your own infrastructure with no external network calls. Contact sales for architecture details.',
  },
  {
    q: 'Which languages are supported?',
    a: 'Java, Python, Go, JavaScript/TypeScript, C#, C/C++, Rust, Ruby, PHP—plus config files (nginx, OpenSSH, Terraform, Kubernetes) and certificates (PEM, DER, PKCS#12, JKS).',
  },
  {
    q: 'What is a CBOM?',
    a: 'A Cryptography Bill of Materials (CBOM) is a structured inventory of all cryptographic assets in your software—algorithms, key lengths, certificates, protocols. CipherQC outputs CycloneDX 1.6 CBOMs that auditors and regulators increasingly require.',
  },
  {
    q: 'What about FIPS certification?',
    a: 'CipherQC generates fixes that use FIPS-validated modules (BouncyCastle FIPS, OpenSSL 3 FIPS provider) when available. We only emit FIPS-final algorithms (ML-KEM, ML-DSA) unless your policy explicitly allows draft standards.',
  },
  {
    q: 'How do I get started?',
    a: 'Sign up for the waitlist above, or run `cipherqc scan .` locally right now. The CLI is free for public repos.',
  },
];

export function FAQ() {
  const [openIndex, setOpenIndex] = useState<number | null>(null);

  return (
    <section className="section" id="faq">
      <div className="container max-w-3xl">
        <div className="mb-12">
          <h2 className="section-heading">FAQ</h2>
        </div>

        <div className="space-y-3">
          {faqs.map((faq, i) => (
            <div key={i} className="card overflow-hidden">
              <button
                onClick={() => setOpenIndex(openIndex === i ? null : i)}
                className="w-full px-5 py-4 flex items-center justify-between text-left"
              >
                <h3 className="font-medium text-[var(--color-text-primary)] pr-4">
                  {faq.q}
                </h3>
                <svg
                  className={`w-5 h-5 text-[var(--color-accent)] shrink-0 transition-transform duration-200 ${openIndex === i ? 'rotate-180' : ''}`}
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
                </svg>
              </button>
              <div
                className={`px-5 overflow-hidden transition-all duration-200 ${
                  openIndex === i ? 'max-h-96 pb-4' : 'max-h-0'
                }`}
              >
                <p className="text-sm text-[var(--color-text-secondary)] leading-relaxed">
                  {faq.a}
                </p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
