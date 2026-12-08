export function Footer() {
  return (
    <footer className="bg-background border-t py-12 px-4">
      <div className="max-w-4xl mx-auto">
        <div className="grid gap-8 md:grid-cols-4 mb-8">
          <div>
            <h4 className="font-semibold text-foreground mb-3">Product</h4>
            <ul className="space-y-2 text-sm text-text-secondary">
              <li>
                <a href="#how-it-works" className="hover:text-accent">
                  Features
                </a>
              </li>
              <li>
                <a href="#pricing" className="hover:text-accent">
                  Pricing
                </a>
              </li>
              <li>
                <span className="text-text-tertiary">
                  Docs{' '}
                  <span className="text-xs text-warning">coming soon</span>
                </span>
              </li>
              <li>
                <span className="text-text-tertiary">
                  Changelog{' '}
                  <span className="text-xs text-warning">coming soon</span>
                </span>
              </li>
            </ul>
          </div>

          <div>
            <h4 className="font-semibold text-foreground mb-3">Company</h4>
            <ul className="space-y-2 text-sm text-text-secondary">
              <li>
                <span className="text-text-tertiary">
                  About{' '}
                  <span className="text-xs text-warning">coming soon</span>
                </span>
              </li>
              <li>
                <span className="text-text-tertiary">
                  Blog{' '}
                  <span className="text-xs text-warning">coming soon</span>
                </span>
              </li>
            </ul>
          </div>

          <div>
            <h4 className="font-semibold text-foreground mb-3">Legal</h4>
            <ul className="space-y-2 text-sm text-text-secondary">
              <li>
                <span className="text-text-tertiary">Privacy Policy</span>
              </li>
              <li>
                <span className="text-text-tertiary">Terms of Service</span>
              </li>
            </ul>
          </div>

          <div>
            <h4 className="font-semibold text-foreground mb-3">Security</h4>
            <ul className="space-y-2 text-sm text-text-secondary">
              <li>
                <a
                  href="mailto:security@cipherqc.dev"
                  className="hover:text-accent"
                >
                  Report a vulnerability
                </a>
              </li>
            </ul>
          </div>
        </div>

        <div className="border-t pt-8 text-center text-sm text-text-tertiary">
          <p>© 2024 CipherQC. Built for the post-quantum future.</p>
        </div>
      </div>
    </footer>
  );
}
