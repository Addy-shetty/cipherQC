'use client';

import { useState, useEffect } from 'react';

const links = [
  { href: '#how-it-works', label: 'How it works' },
  { href: '#compliance', label: 'Compliance' },
  { href: '#pricing', label: 'Pricing' },
  { href: '#', label: 'Docs', soon: true },
];

export function Nav() {
  const [scrolled, setScrolled] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);

  useEffect(() => {
    const handleScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <nav
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
        scrolled ? 'bg-[var(--color-bg-primary)]/80 backdrop-blur-lg border-b border-[var(--color-border)]' : ''
      }`}
    >
      <div className="container flex items-center justify-between h-16">
        {/* Wordmark */}
        <a href="/" className="flex items-center gap-2 font-display font-semibold text-lg">
          <svg className="w-6 h-6 text-[var(--color-accent)]" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
            <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
          </svg>
          CipherQC
        </a>

        {/* Desktop links */}
        <div className="hidden md:flex items-center gap-8">
          {links.map((link) => (
            <a
              key={link.label}
              href={link.href}
              className={`text-sm transition-colors ${
                link.soon
                  ? 'text-[var(--color-text-tertiary)] cursor-default'
                  : 'text-[var(--color-text-secondary)] hover:text-[var(--color-text-primary)]'
              }`}
            >
              {link.label}
              {link.soon && <span className="ml-1 text-xs text-[var(--color-warning)]">soon</span>}
            </a>
          ))}
        </div>

        {/* Desktop CTAs */}
        <div className="hidden md:flex items-center gap-3">
          <a href="#" className="text-sm text-[var(--color-text-secondary)] hover:text-[var(--color-text-primary)] transition-colors">
            Sign in
          </a>
          <a href="#hero" className="btn btn-primary text-sm py-2 px-4">
            Join the waitlist
          </a>
        </div>

        {/* Mobile menu button */}
        <button
          className="md:hidden p-2 text-[var(--color-text-secondary)]"
          onClick={() => setMobileOpen(!mobileOpen)}
          aria-label="Toggle menu"
        >
          <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            {mobileOpen ? (
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            ) : (
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
            )}
          </svg>
        </button>
      </div>

      {/* Mobile menu */}
      {mobileOpen && (
        <div className="md:hidden bg-[var(--color-bg-secondary)] border-b border-[var(--color-border)]">
          <div className="container py-4 space-y-4">
            {links.map((link) => (
              <a
                key={link.label}
                href={link.href}
                className="block text-[var(--color-text-secondary)] hover:text-[var(--color-text-primary)]"
                onClick={() => setMobileOpen(false)}
              >
                {link.label}
                {link.soon && <span className="ml-2 text-xs text-[var(--color-warning)]">soon</span>}
              </a>
            ))}
            <div className="pt-4 border-t border-[var(--color-border)] space-y-3">
              <a href="#" className="block text-[var(--color-text-secondary)]">Sign in</a>
              <a href="#hero" className="btn btn-primary w-full" onClick={() => setMobileOpen(false)}>
                Join the waitlist
              </a>
            </div>
          </div>
        </div>
      )}
    </nav>
  );
}
