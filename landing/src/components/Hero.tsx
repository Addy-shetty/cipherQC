'use client';

import { useState } from 'react';

export function Hero() {
  const [email, setEmail] = useState('');
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitted(true);
  };

  return (
    <section id="hero" className="relative pt-24 pb-16 md:pt-32 md:pb-24 overflow-hidden">
      {/* Lattice background */}
      <div className="absolute inset-0 lattice-bg" />

      <div className="container relative">
        <div className="grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
          {/* Left: Copy */}
          <div className="max-w-xl">
            {/* Eyebrow */}
            <p className="text-sm text-[var(--color-text-tertiary)] mb-4 font-mono">
              Post-quantum migration for code, config and certificates
            </p>

            {/* Headline */}
            <h1 className="font-display text-[2.5rem] md:text-[3.5rem] leading-[1.05] font-semibold mb-6">
              Find quantum-vulnerable crypto.{' '}
              <span className="text-[var(--color-accent)]">Ship tested fixes.</span>
            </h1>

            {/* Subhead */}
            <p className="text-lg text-[var(--color-text-secondary)] mb-8 leading-relaxed max-w-lg">
              CipherQC scans your repos for RSA, ECC, and other algorithms that quantum computers will break—then opens PRs that migrate to ML-KEM and ML-DSA.
            </p>

            {/* CTAs */}
            {!submitted ? (
              <form onSubmit={handleSubmit} className="flex flex-col sm:flex-row gap-3 mb-4">
                <input
                  type="email"
                  required
                  placeholder="you@company.com"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="flex-1 px-4 py-3 bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg text-[var(--color-text-primary)] placeholder:text-[var(--color-text-tertiary)] focus:border-[var(--color-accent)] focus:outline-none transition-colors"
                />
                <button type="submit" className="btn btn-primary whitespace-nowrap">
                  Join the waitlist
                </button>
              </form>
            ) : (
              <div className="flex items-center gap-2 px-4 py-3 rounded-lg bg-[var(--color-accent-muted)] border border-[var(--color-accent)]/20 mb-4">
                <svg className="w-5 h-5 text-[var(--color-accent)]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span className="text-[var(--color-accent)]">You&apos;re on the list. We&apos;ll be in touch.</span>
              </div>
            )}

            <a href="#pricing" className="btn btn-secondary">
              Book a readiness assessment
            </a>

            {/* Facts row */}
            <div className="mt-10 flex flex-wrap gap-x-6 gap-y-2 text-sm text-[var(--color-text-tertiary)]">
              <span>CycloneDX 1.6 CBOM</span>
              <span>·</span>
              <span>NIST FIPS 203/204</span>
              <span>·</span>
              <span>GitHub-native</span>
              <span>·</span>
              <span>MCP for AI agents</span>
            </div>
          </div>

          {/* Right: Product visual */}
          <div className="relative lg:pl-8">
            {/* PR Card */}
            <div className="product-card p-5 mb-4 relative z-10">
              <div className="flex items-start justify-between mb-4">
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    <svg className="w-4 h-4 text-[var(--color-accent)]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
                    </svg>
                    <span className="text-xs text-[var(--color-text-tertiary)]">Pull Request</span>
                  </div>
                  <h3 className="font-medium text-[var(--color-text-primary)]">
                    Migrate key exchange to ML-KEM-768
                  </h3>
                </div>
                <span className="badge badge-safe">Ready</span>
              </div>

              {/* Checks */}
              <div className="flex flex-wrap gap-4 mb-4 text-sm">
                <span className="flex items-center gap-1.5 text-[var(--color-safe)]">
                  <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Build
                </span>
                <span className="flex items-center gap-1.5 text-[var(--color-safe)]">
                  <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Tests
                </span>
                <span className="flex items-center gap-1.5 text-[var(--color-safe)]">
                  <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  KATs
                </span>
              </div>

              {/* Code diff */}
              <div className="code-block p-3 text-xs">
                <div className="flex items-center gap-2 text-[var(--color-text-tertiary)] mb-2">
                  <span>payments-api/crypto.py</span>
                </div>
                <div className="space-y-1">
                  <div className="flex">
                    <span className="w-6 text-[var(--color-critical)]">-</span>
                    <span className="text-[var(--color-critical)]/80">cipher = PKCS1_OAEP.new(RSA.import_key(pub))</span>
                  </div>
                  <div className="flex">
                    <span className="w-6 text-[var(--color-safe)]">+</span>
                    <span className="text-[var(--color-safe)]/80">kem = ML_KEM_768.encapsulate(pub_key)</span>
                  </div>
                </div>
              </div>
            </div>

            {/* Risk Queue Card - overlapping */}
            <div className="product-card p-4 w-72 absolute -bottom-4 -left-4 lg:left-0 z-0">
              <div className="flex items-center justify-between mb-3">
                <span className="text-xs text-[var(--color-text-tertiary)]">Risk Queue</span>
                <span className="text-xs text-[var(--color-text-tertiary)]">3 critical</span>
              </div>
              <div className="space-y-2">
                <div className="flex items-center justify-between p-2 rounded bg-[var(--color-bg-tertiary)]">
                  <div className="flex items-center gap-2">
                    <span className="w-2 h-2 rounded-full bg-[var(--color-critical)]"></span>
                    <span className="text-sm">payments-api</span>
                  </div>
                  <span className="text-sm font-mono text-[var(--color-critical)]">94</span>
                </div>
                <div className="flex items-center justify-between p-2 rounded bg-[var(--color-bg-tertiary)]">
                  <div className="flex items-center gap-2">
                    <span className="w-2 h-2 rounded-full bg-[var(--color-critical)]"></span>
                    <span className="text-sm">auth-service</span>
                  </div>
                  <span className="text-sm font-mono text-[var(--color-critical)]">89</span>
                </div>
                <div className="flex items-center justify-between p-2 rounded bg-[var(--color-bg-tertiary)]">
                  <div className="flex items-center gap-2">
                    <span className="w-2 h-2 rounded-full bg-[var(--color-high)]"></span>
                    <span className="text-sm">user-api</span>
                  </div>
                  <span className="text-sm font-mono text-[var(--color-high)]">72</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
