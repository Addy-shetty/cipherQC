'use client';

import { useState } from 'react';

export function Hero() {
  const [email, setEmail] = useState('');
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    // Stub: would POST to /api/waitlist
    setSubmitted(true);
  };

  return (
    <section className="bg-background py-16 md:py-24 px-4">
      <div className="max-w-4xl mx-auto text-center">
        <p className="text-sm font-medium text-safe mb-4">
          Developed by CipherQC
        </p>
        <h1 className="text-3xl md:text-5xl font-bold text-foreground mb-6 leading-tight">
          Find quantum-vulnerable crypto.
          <br />
          Ship tested fixes.
        </h1>
        <p className="text-lg text-text-secondary mb-8 max-w-2xl mx-auto">
          CipherQC scans your code, config, certificates and dependencies for
          RSA, ECC, and other algorithms that quantum computers will break. It
          ranks findings by compliance deadlines and opens pull requests that
          migrate to post-quantum cryptography.
        </p>

        {!submitted ? (
          <form
            onSubmit={handleSubmit}
            className="flex flex-col sm:flex-row gap-3 justify-center max-w-md mx-auto"
          >
            <input
              type="email"
              required
              placeholder="you@company.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="flex-1 px-4 py-3 rounded-lg border bg-bg-secondary text-foreground placeholder:text-text-tertiary focus:ring-2 focus:ring-accent focus:border-transparent"
            />
            <button
              type="submit"
              className="px-6 py-3 bg-accent hover:bg-accent-hover text-white font-medium rounded-lg transition-colors min-h-[44px]"
            >
              Join the waitlist
            </button>
          </form>
        ) : (
          <p className="text-safe font-medium">
            Thanks! We&apos;ll be in touch soon.
          </p>
        )}

        <p className="mt-4 text-sm text-text-tertiary">
          Or{' '}
          <a href="#pricing" className="text-accent hover:underline">
            book a readiness assessment
          </a>
        </p>
      </div>
    </section>
  );
}
