# CipherQC — UI Inspiration

References for dashboard and landing page design. Borrow patterns only — never copy assets, logos, or exact layouts.

---

## Linear

**URL:** linear.app

**What to borrow:**
- Keyboard-first navigation (⌘K command palette)
- Quiet density — lots of information without feeling cluttered
- Subtle hover states
- Side panel workflows (click row → details slide in)
- Minimal chrome, maximum content

**Apply to:**
- Command palette implementation
- Risk queue → detail panel interaction
- Overall navigation feel

---

## Vercel Dashboard

**URL:** vercel.com/dashboard

**What to borrow:**
- Clean deployment/PR status lists
- Monochrome base with single accent colour
- Status indicators that are scannable
- Build logs presentation
- Project switcher pattern

**Apply to:**
- Fix pipeline view (PR status list)
- Scan history presentation
- Org/repo switching

---

## GitHub Code Scanning / Advanced Security

**URL:** github.com (Security tab on a repo)

**What to borrow:**
- How findings link to specific code locations
- Severity filtering UX
- Finding → PR connection visualization
- SARIF-based alert presentation
- Dismissal/resolution workflows

**Apply to:**
- Risk queue item linking to source
- Finding detail panel code view
- Status transition flows

---

## Snyk

**URL:** snyk.io/product/

**What to borrow:**
- Risk prioritization views (not just severity, but exploitability)
- "Fix" call-to-action placement (prominent, contextual)
- Issue grouping by dependency/file
- Remediation guidance inline

**Apply to:**
- Risk scoring explanation
- "Generate fix PR" button placement
- Grouping findings by service/file

---

## Wiz

**URL:** wiz.io

**What to borrow:**
- Security graph visualization concepts
- Risk contextualization (exposure, blast radius)
- Priority scoring explanations
- Cloud security posture dashboards

**Apply to:**
- Risk factor breakdown in detail panel
- Future: CBOM graph visualization
- Compliance readiness gauges

---

## SonarQube

**URL:** sonarqube.org

**What to borrow:**
- Quality gate pass/fail framing
- Coverage/debt metrics presentation
- Project-level health indicators
- Historical trend charts

**Apply to:**
- Compliance view (pass/fail per profile)
- Readiness percentage displays
- Trend charts on overview

---

## Cloudflare Radar (Post-Quantum Page)

**URL:** radar.cloudflare.com/adoption-and-usage

**What to borrow:**
- Simple, honest adoption-over-time charts
- Clear data presentation without marketing spin
- Methodology transparency

**Apply to:**
- PQC adoption progress charts
- Findings-over-time trends
- Compliance progress visualization

---

## Stripe Docs

**URL:** stripe.com/docs

**What to borrow:**
- Clear code samples with language switcher
- Copy-to-clipboard functionality
- Request/response formatting
- API reference layout

**Apply to:**
- CLI usage documentation on landing page
- MCP tool documentation
- Code examples in fix explanations

---

## Anti-patterns to avoid

| Don't | Why |
|-------|-----|
| Pie charts | Hard to compare, wastes space |
| 3D effects | Dated, distracting |
| Gradient fills in charts | Reduces clarity |
| Auto-playing animations | Accessibility issue, distracting |
| Infinite scroll for critical data | Hard to reference, share |
| Modal overuse | Interrupts flow |
| Tiny click targets | Mobile/accessibility fail |
| Colour-only status indicators | Accessibility fail |

---

## Mood words

- **Calm** — not alarming despite showing security issues
- **Dense** — information-rich without clutter
- **Trustworthy** — professional, accurate, no hype
- **Actionable** — every screen leads to a next step
- **Fast** — snappy interactions, no spinners where avoidable

---

*Last updated: 2026-12-08*
