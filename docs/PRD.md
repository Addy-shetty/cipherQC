# CipherQC — Product Requirements Document

## Problem

Quantum computers capable of breaking RSA, ECC, and DH cryptography are projected within 10–15 years. Organisations face hard compliance deadlines:

- **NIST IR 8547**: Deprecated after 2030, disallowed after 2035
- **CNSA 2.0**: NSS acquisition gate 1 January 2027
- **India DST**: Enterprise foundations by 2028, high-priority systems by 2030
- **EU Roadmap**: High-risk systems by 2030, all systems by 2035

Most organisations don't know where their quantum-vulnerable crypto lives. Finding it manually is slow. Migrating it safely requires expertise most teams lack. Proving compliance requires evidence auditors accept.

## Target users and buyers

### Primary: India BFSI (via assessment service)
- **Buyer**: CISO, Head of IT Risk at banks, NBFCs, insurance companies
- **User**: Security team running assessments
- **Need**: CERT-In CBOM compliance, RBI audit evidence, deadline tracking
- **Go-to-market**: Readiness assessment service using CipherQC tooling

### Secondary: Software vendors and fintechs (self-serve)
- **Buyer**: VP Engineering, Security Lead
- **User**: Developers receiving fix PRs
- **Need**: Automated fixes that don't break builds, clear PR explanations
- **Go-to-market**: GitHub App install, free for public repos

### Tertiary: Global enterprises
- **Buyer**: CISO
- **User**: Security and compliance teams
- **Need**: Multi-repo dashboard, SSO, on-prem deployment
- **Go-to-market**: Enterprise tier with Helm chart

## Jobs to be done

1. **Know my exposure** — See all quantum-vulnerable crypto across my repos, ranked by risk
2. **Meet my deadline** — Track progress against NIST/CNSA/India/EU compliance timelines
3. **Fix without breaking** — Get tested PRs that migrate to PQC without manual crypto work
4. **Prove it to auditors** — Export CycloneDX CBOMs and PDF reports that satisfy compliance

## User stories by milestone

### M0: Benchmark
- As a **developer**, I can run `cipherqc bench` to see precision/recall of detection vs. a labelled corpus, so I can trust detection accuracy.

### M1: Detect MVP
- As a **security engineer**, I can run `cipherqc scan . --profile nist-ir-8547` to get a SARIF file of findings ranked by risk, so I know where to focus.
- As a **developer using Claude Code**, I can call `pqc_scan` via MCP to see findings while editing, so I can fix issues inline.
- As an **auditor**, I can get a CycloneDX 1.6 CBOM from a scan, so I have standards-compliant evidence.

### M1b: Design system + landing page
- As a **potential customer**, I can visit the landing page to understand the product and join the waitlist.
- As a **designer**, I have documented tokens and components in `docs/DESIGN-SYSTEM.md`.

### M2: Tier 1 autofix + GitHub App
- As a **developer**, I receive a PR that fixes nginx/sshd/java.security config to use ML-KEM hybrids, with passing tests.
- As a **repo admin**, I install the GitHub App and see check runs on PRs flagging new critical findings.
- As a **security lead**, I configure auto-fix behaviour via `.cipherqc.yml`.

### M3: Dashboard v1
- As a **security lead**, I see an overview of my org's PQC readiness with findings by severity.
- As an **app owner**, I see only my repos' findings and can trigger fix PRs from the risk queue.
- As an **auditor**, I export a PDF compliance report for a specific policy profile.

### M4: Tier 2 agent fixes + verify
- As a **developer**, I receive LLM-drafted PRs that migrate code-level RSA/ECDH to ML-KEM with crypto-agility wrappers.
- As a **security engineer**, I see verification logs showing build passed, tests passed, KATs passed.
- As a **developer**, findings that can't be auto-fixed get Tier 3 migration plan issues instead.

### M5: Enterprise
- As an **enterprise admin**, I log in via SSO (OIDC/SAML) and see only my org's data.
- As an **ops engineer**, I deploy on-prem using the Helm chart.
- As a **SonarQube user**, I see CipherQC findings in my SonarQube dashboard linked to fix PRs.

## Non-goals (MVP)

- Implementing PQC algorithms ourselves
- QKD (Quantum Key Distribution)
- HSM/firmware patching automation
- General SAST or SBOM vulnerability management
- Supporting every language at once

## Success metrics

| Metric | Target | Milestone |
|--------|--------|-----------|
| Detection precision (benchmark) | ≥95% | M1 |
| Detection recall (benchmark) | ≥90% | M1 |
| Tier 1 fix success rate | 100% clean apply + tests pass | M2 |
| Tier 2 fix success rate | ≥60% pass verification, no human edits | M4 |
| Landing page Lighthouse scores | ≥90 (perf, a11y, SEO) | M1b |
| Dashboard axe violations | 0 serious | M3 |

## Pricing assumptions

| Tier | Features | Price |
|------|----------|-------|
| Free | Public repos, detection only | $0 |
| Pro | Private repos, Tier 1 fixes, dashboard | $X/repo/month |
| Team | Tier 2 fixes, compliance reports | $Y/repo/month |
| Enterprise | SSO, on-prem, audit log, SLA | Contact us |

*Exact pricing TBD based on market research.*

## Resolved questions

1. **CLI name**: `cipherqc` (matches product name)
2. **MCP tool prefix**: Keep `pqc_` (established convention); brand via "Developed by CipherQC"
3. **Tier 2 success target**: 60% confirmed as reasonable baseline
4. **On-prem data retention**: 3-9 months, configurable per contract

---

*Last updated: 2026-12-08*
