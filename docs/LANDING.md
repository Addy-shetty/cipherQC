# CipherQC — Landing Page Brief

Public marketing site at `landing/`. Next.js static export, same design system as dashboard.

---

## Sections

### 1. Hero

**Headline:** Find quantum-vulnerable crypto. Ship tested fixes.

**Subhead:** CipherQC scans your code, config, certificates and dependencies for RSA, ECC, and other algorithms that quantum computers will break. It ranks findings by compliance deadlines and opens pull requests that migrate to post-quantum cryptography.

**Primary CTA:** Install the GitHub App *(or "Join the waitlist" pre-launch)*

**Secondary CTA:** Book a readiness assessment

**Visual:** Product screenshot showing the risk queue with a finding detail panel open.

---

### 2. The Problem (with cited deadlines)

**Headline:** Quantum computers will break today's encryption. The deadlines are real.

| Standard | Deadline | Citation |
|----------|----------|----------|
| NIST IR 8547 | Deprecated 2030, disallowed 2035 | [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/ipd) |
| CNSA 2.0 | NSS acquisition gate: 1 Jan 2027 | [NSA CNSA 2.0](https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF) |
| India DST | Enterprises: foundations 2028, high-priority 2030 | [DST Quantum Mission](https://dst.gov.in/national-quantum-mission) |
| EU | High-risk by 2030, complete by 2035 | [ENISA PQC Report](https://www.enisa.europa.eu/publications/post-quantum-cryptography-current-state-and-quantum-mitigation) |

**Body:** Most organisations don't know where their quantum-vulnerable crypto lives. Finding it manually is slow. Migrating it safely requires expertise most teams lack. Proving compliance requires evidence auditors accept.

---

### 3. How It Works

**Headline:** From vulnerable to compliant in 5 steps

1. **Ingest** — CipherQC scans your repos: code, config files, certificates, dependencies
2. **Score** — Each finding is ranked by usage, exposure, data lifetime, and compliance deadlines
3. **Map** — Findings map to NIST post-quantum algorithms (ML-KEM, ML-DSA)
4. **Fix** — Deterministic rewrites for config; LLM-drafted patches for code, with tests
5. **Report** — SARIF for GitHub, CycloneDX CBOM for auditors, PDF for compliance

**Visual:** Diagram or animation showing the flow.

---

### 4. Who It's For

**Headline:** Built for security teams and developers

**Security leads at banks and NBFCs**
- Track quantum readiness across hundreds of repos
- Meet CERT-In CBOM requirements
- Export compliance reports for auditors

**Engineering at software vendors and fintechs**
- Get fix PRs that don't break builds
- Understand why each change is needed
- Ship PQC migration without becoming crypto experts

---

### 5. Integrations

**Headline:** Works where you work

| Integration | Description |
|-------------|-------------|
| **GitHub** | App installs in seconds, scans PRs, uploads SARIF |
| **CLI** | `cipherqc scan` runs offline in any CI pipeline |
| **MCP** | AI coding agents (Claude Code, Cursor) can scan and fix while you edit |
| **SonarQube** | Import findings via generic issue import *(coming soon)* |
| **CycloneDX** | Standard CBOM output for your existing toolchain |

---

### 6. Compliance Profiles

**Headline:** One tool, multiple standards

| Profile | Coverage |
|---------|----------|
| **NIST IR 8547** | US federal transition timeline |
| **CNSA 2.0** | NSS/DoD requirements *(coming soon)* |
| **EU Roadmap** | European Commission recommendations *(coming soon)* |
| **India DST** | CERT-In CBOM, enterprise deadlines |

---

### 7. Pricing

**Headline:** Start free, scale as you grow

| Tier | Features | Price |
|------|----------|-------|
| **Free** | Public repos, detection only | $0 |
| **Pro** | Private repos, Tier 1 fixes, dashboard | Coming soon |
| **Team** | Tier 2 fixes, compliance reports | Coming soon |
| **Enterprise** | SSO, on-prem, audit log, SLA | Contact us |

**CTA:** Join the waitlist for early access pricing

---

### 8. FAQ

**Q: Does CipherQC implement post-quantum algorithms?**
A: No. CipherQC detects vulnerable crypto and generates fixes that call vetted library APIs (JDK 24, BouncyCastle, OpenSSL 3.5+, Go 1.24+). We never implement cryptographic primitives.

**Q: Which languages are supported?**
A: Java, Python, Go, JavaScript/TypeScript, C#, C/C++, Rust, Ruby, PHP, plus config files (nginx, OpenSSH, Terraform) and certificates.

**Q: What if a fix can't be automated?**
A: CipherQC generates a migration plan as a GitHub issue with steps, blast radius, and owner assignments.

**Q: Is my code sent to the cloud?**
A: The CLI works fully offline. The GitHub App clones repos into ephemeral containers that are deleted after each scan. Enterprise tier includes on-prem deployment.

**Q: How do I get started?**
A: Install the GitHub App on your org, or run `cipherqc scan .` locally.

---

### 9. Footer

- **Product:** Features, Pricing, Docs, Changelog
- **Company:** About, Blog, Careers *(coming soon)*
- **Legal:** Privacy Policy, Terms of Service, Security
- **Contact:** security@cipherqc.dev *(placeholder)*

**Security contact:** Responsible disclosure policy link

---

## SEO

**Title:** CipherQC — Find Quantum-Vulnerable Crypto, Ship Tested Fixes

**Description:** CipherQC scans code, config, and certificates for RSA, ECC, and other quantum-vulnerable cryptography. Get risk-ranked findings and automated PRs that migrate to ML-KEM and ML-DSA.

**Keywords:** post-quantum cryptography, PQC migration, ML-KEM, ML-DSA, NIST quantum, CNSA 2.0, crypto inventory, CBOM

**Open Graph image:** Dashboard screenshot with risk queue visible

---

## Honesty rules

- No invented customer logos
- No testimonials without real customers
- No statistics without sources
- No certifications we don't have
- Every regulatory claim links to its source
- Mark unbuilt features as "coming soon"

---

## Technical requirements

- Responsive to 360px width
- Lighthouse ≥ 90 (performance, accessibility, SEO)
- Static export (Next.js `output: 'export'`)
- Optimized images (next/image, WebP)
- SEO: meta tags, OG image, sitemap.xml, robots.txt
- Analytics: privacy-respecting, no cookies before consent
- Waitlist form: posts to API, spam protection (honeypot + rate limit), privacy notice

---

*Last updated: 2026-12-08*
