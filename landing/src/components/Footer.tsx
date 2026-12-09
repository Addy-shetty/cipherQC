export function Footer() {
  return (
    <footer className="border-t border-[var(--color-border-subtle)] py-12">
      <div className="container">
        <div className="grid gap-8 md:grid-cols-5 mb-8">
          {/* Brand */}
          <div className="md:col-span-2">
            <div className="flex items-center gap-2 mb-3">
              <svg className="w-5 h-5 text-[var(--color-accent)]" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
                <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
              </svg>
              <span className="font-display font-semibold text-[var(--color-text-primary)]">CipherQC</span>
            </div>
            <p className="text-sm text-[var(--color-text-tertiary)] max-w-xs">
              Post-quantum cryptography migration for code, config and certificates.
            </p>
          </div>

          {/* Product */}
          <div>
            <h4 className="text-sm font-medium text-[var(--color-text-primary)] mb-3">Product</h4>
            <ul className="space-y-2 text-sm">
              <li><a href="#how-it-works" className="text-[var(--color-text-tertiary)] hover:text-[var(--color-accent)] transition-colors">Features</a></li>
              <li><a href="#pricing" className="text-[var(--color-text-tertiary)] hover:text-[var(--color-accent)] transition-colors">Pricing</a></li>
              <li><span className="text-[var(--color-text-tertiary)]">Docs <span className="text-xs text-[var(--color-warning)]">soon</span></span></li>
              <li><span className="text-[var(--color-text-tertiary)]">Changelog <span className="text-xs text-[var(--color-warning)]">soon</span></span></li>
            </ul>
          </div>

          {/* Company */}
          <div>
            <h4 className="text-sm font-medium text-[var(--color-text-primary)] mb-3">Company</h4>
            <ul className="space-y-2 text-sm">
              <li><span className="text-[var(--color-text-tertiary)]">About <span className="text-xs text-[var(--color-warning)]">soon</span></span></li>
              <li><span className="text-[var(--color-text-tertiary)]">Blog <span className="text-xs text-[var(--color-warning)]">soon</span></span></li>
            </ul>
          </div>

          {/* Security & Legal */}
          <div>
            <h4 className="text-sm font-medium text-[var(--color-text-primary)] mb-3">Security</h4>
            <ul className="space-y-2 text-sm">
              <li><a href="mailto:security@cipherqc.dev" className="text-[var(--color-text-tertiary)] hover:text-[var(--color-accent)] transition-colors">Report a vulnerability</a></li>
              <li><a href="#" className="text-[var(--color-text-tertiary)] hover:text-[var(--color-accent)] transition-colors">Privacy Policy</a></li>
              <li><a href="#" className="text-[var(--color-text-tertiary)] hover:text-[var(--color-accent)] transition-colors">Terms</a></li>
            </ul>
          </div>
        </div>

        <div className="border-t border-[var(--color-border-subtle)] pt-8 text-center">
          <p className="text-sm text-[var(--color-text-tertiary)]">
            © {new Date().getFullYear()} CipherQC. Built for the post-quantum future.
          </p>
        </div>
      </div>
    </footer>
  );
}
