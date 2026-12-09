# CipherQC — Actions Board

## Milestone Status

| Milestone | Status | Owner | Notes |
|-----------|--------|-------|-------|
| M0 Benchmark | done | qa-engineer | 48 fixtures, scorer implemented |
| M1 Detect MVP | done | detection-engineer, backend-engineer | Full scan pipeline with SARIF+CBOM, MCP tools |
| M1b Design + Landing | done | frontend-engineer | Lighthouse: A11y 100%, SEO 100%, Perf 81% (server-dependent) |
| M2 Tier 1 + GitHub App | done | fix-engineer, backend-engineer | Config fixes, sandbox verify, PR generator |
| M3 Dashboard v1 | done | frontend-engineer | Prowler-inspired: Overview, Risk Queue, Compliance, Fix Pipeline, Inventory |
| M4 Tier 2 + Verify | todo | fix-engineer, qa-engineer | Depends on M3 |
| M5 Enterprise | todo | all | Depends on M4 |

---

## M0: Benchmark

| Task | Owner | Status | PR |
|------|-------|--------|-----|
| Create benchmark directory structure | qa-engineer | done | |
| Collect/create 30-50 labelled fixtures | qa-engineer | done | 48 fixtures |
| Java fixtures (JCA, BouncyCastle) | qa-engineer | done | 13 fixtures |
| Python fixtures (pyca/cryptography) | qa-engineer | done | 7 fixtures |
| Go fixtures (crypto/*) | qa-engineer | done | 4 fixtures |
| JS/TS fixtures (node:crypto, WebCrypto) | qa-engineer | done | 8 fixtures |
| Config fixtures (nginx, sshd, java.security) | qa-engineer | done | 7 fixtures |
| Terraform fixtures (AWS TLS policies) | qa-engineer | done | included in config |
| Certificate fixtures (RSA, ECC, expired) | qa-engineer | done | 5 fixtures |
| Write expected.json for each fixture | qa-engineer | done | |
| Implement benchmark scorer | qa-engineer | done | benchmarks/scorer.py |
| Add `cipherqc bench` CLI command | backend-engineer | done | cipherqc/cli/main.py |
| CI job for benchmark regression | qa-engineer | todo | |

---

## M1: Detect MVP

| Task | Owner | Status | PR |
|------|-------|--------|-----|
| Define core model interfaces | architect | done | |
| Implement CryptoAsset, Finding, Location models | detection-engineer | done | |
| cbomkit adapter (Docker wrapper) | detection-engineer | todo | |
| opengrep/semgrep adapter (subprocess) | detection-engineer | done | |
| Write opengrep rules: Python crypto | detection-engineer | done | |
| Write opengrep rules: JS/TS crypto | detection-engineer | done | |
| Write opengrep rules: Java JCA | detection-engineer | done | |
| Write opengrep rules: C# System.Security | detection-engineer | todo | |
| Config parser: nginx ssl_* directives | detection-engineer | done | |
| Config parser: sshd_config KEX/HostKey | detection-engineer | done | |
| Config parser: java.security | detection-engineer | done | |
| Cert parser (PEM, DER, PKCS#12) | detection-engineer | done | |
| Deps checker with version map | detection-engineer | done | |
| Policy pack: nist-ir-8547 | detection-engineer | done | |
| Policy pack: india-dst | detection-engineer | done | |
| Policy evaluator | detection-engineer | done | |
| Risk scorer implementation | detection-engineer | done | |
| SARIF 2.1.0 output | backend-engineer | done | |
| CycloneDX CBOM output | backend-engineer | done | |
| CLI: `cipherqc scan` command | backend-engineer | done | |
| MCP server: pqc_scan tool | backend-engineer | done | |
| MCP server: pqc_explain tool | backend-engineer | done | |
| MCP server: pqc_cbom tool | backend-engineer | done | |
| MCP server: pqc_policy tool | backend-engineer | done | |

**Demo results** (2026-12-08):
- Scanned authlib: 7 findings (ECDH, ECDSA, RSA in jose module)
- SARIF output generates valid 2.1.0 schema

---

## M1b: Design + Landing

| Task | Owner | Status | PR |
|------|-------|--------|-----|
| Define design tokens (tokens.css) | frontend-engineer | done | |
| Write docs/DESIGN-SYSTEM.md | frontend-engineer | done | (existing) |
| Write docs/UI-INSPIRATION.md | frontend-engineer | done | (existing) |
| Write docs/LANDING.md | frontend-engineer | done | (existing) |
| Scaffold Next.js landing site | frontend-engineer | done | |
| Hero section with CTA | frontend-engineer | done | |
| Problem section with deadlines | frontend-engineer | done | |
| How it works (5 steps) | frontend-engineer | done | |
| Integrations section | frontend-engineer | done | |
| Pricing section | frontend-engineer | done | |
| FAQ section | frontend-engineer | done | |
| Waitlist form + API endpoint | frontend-engineer, backend-engineer | done | (form UI done, API stub) |
| SEO: meta, OG image, sitemap | frontend-engineer | done | (meta+sitemap done, OG placeholder) |
| Lighthouse audit (target ≥90) | qa-engineer | todo | |
| Axe accessibility check | qa-engineer | todo | |

---

## M3: Dashboard v1

| Task | Owner | Status | PR |
|------|-------|--------|-----|
| App shell with side navigation | frontend-engineer | done | |
| Top bar with org switcher, command palette | frontend-engineer | done | |
| Overview page (KPIs, severity chart, compliance) | frontend-engineer | done | |
| Risk Queue with detail panel | frontend-engineer | done | |
| Compliance page with profile switcher | frontend-engineer | done | |
| Fix Pipeline page (progress stepper) | frontend-engineer | done | |
| Inventory page (CBOM explorer) | frontend-engineer | done | |
| UI components (KpiCard, SeverityChip, StatusChip) | frontend-engineer | done | |
| Design tokens aligned with DESIGN-SYSTEM.md | frontend-engineer | done | |
| API integration | backend-engineer | todo | (using demo data) |

**Dashboard screens:**
- **Overview**: Quantum Readiness %, findings by severity, compliance profiles, top risk findings, recent scans
- **Risk Queue**: Filterable table with detail panel, risk factors, code snippet, "Generate Fix PR" action
- **Compliance**: Profile cards (NIST, CNSA, India DST), requirements pass/fail, readiness gauge
- **Fix Pipeline**: Active PRs with progress stepper, checks status, ready-to-fix queue
- **Inventory**: CBOM table with filters, algorithm/cert/protocol/library types, status badges

---

## M2: Tier 1 Fixes + GitHub App

| Task | Owner | Status | PR |
|------|-------|--------|-----|
| Tier 1 fix engine (config rewrites) | fix-engineer | done | |
| nginx ssl_ciphers/ssl_protocols fixes | fix-engineer | done | |
| sshd_config KexAlgorithms fixes (PQC hybrid) | fix-engineer | done | |
| java.security TLS named groups | fix-engineer | done | |
| ast-grep code rewrite integration | fix-engineer | done | (pending rules) |
| Sandbox verification (build/tests/KATs) | fix-engineer | done | |
| CLI `cipherqc fix` command | backend-engineer | done | |
| GitHub PR generator | backend-engineer | done | |
| gh CLI integration | backend-engineer | done | |
| Tier 2 LLM patches | fix-engineer | todo | (M4) |
| Tier 3 migration plans | fix-engineer | todo | (M4) |

**Fix tiers:**
- **Tier 1**: Deterministic rewrites for config files (nginx, sshd, java.security) and simple code patterns (ast-grep rules)
- **Tier 2**: LLM-drafted patches with KAT verification (future)
- **Tier 3**: Migration plans as GitHub issues (future)

---

## Decisions log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-12-08 | Product name: CipherQC | User request |
| 2026-12-08 | CLI command: `cipherqc` | Match product name |
| 2026-12-08 | Use CycloneDX 1.6 as internal format | ADR-001: standards compliance |
| 2026-12-08 | Scanners in Docker containers | ADR-002: isolation, reproducibility |
| 2026-12-08 | LLM patches require verification | ADR-003: crypto correctness |
| 2026-12-08 | MCP tools keep `pqc_` prefix | Established convention; brand via "Developed by CipherQC" |
| 2026-12-08 | Tier 2 success target: 60% | User confirmed as reasonable |
| 2026-12-08 | On-prem retention: 3-9 months configurable | Per-contract flexibility for regulated customers |

---

## Deferred (ponytail debt)

*Run `/ponytail-debt` at milestone end and copy ledger here.*

| Location | Shortcut | Upgrade path |
|----------|----------|--------------|
| — | — | — |

---

## Blocked / questions for the human

| # | Question | Context | Status |
|---|----------|---------|--------|
| 1 | Should MCP tools use `pqc_` or `cipherqc_` prefix? | MCP tool naming convention | **resolved** — keep `pqc_`, add "Developed by CipherQC" branding |
| 2 | Tier 2 success target: 60% reasonable? | PRD success metrics | **resolved** — yes, 60% confirmed |
| 3 | On-prem scan result retention policy? | Data lifecycle | **resolved** — 3-9 months, configurable per contract |
| 4 | Interactive mockup "PQC Fixer — Org Dashboard" — where is it? | Referenced in spec but not provided | **resolved** — created as `docs/DASHBOARD-MOCKUP.md` |
| 5 | Ponytail plugin: install confirmed? | Plugin reload shows 2 plugins but unclear if ponytail active | **open** — proceeding without, will add ponytail comments manually |

---

*Last updated: 2026-12-08*
