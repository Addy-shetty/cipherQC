# CipherQC

**CipherQC** finds quantum-vulnerable cryptography (RSA, ECC, DH, DSA, EdDSA, classically weak primitives) across code, config, certificates, and dependencies, scores risk against compliance deadlines (NIST, CNSA 2.0, India DST), and opens tested pull requests that migrate to NIST post-quantum algorithms (ML-KEM, ML-DSA) behind a crypto-agility layer.

## Repo layout

```
cipherqc/
  core/
    discover/      # adapters: cbomkit, opengrep, config, certs, deps, tls_endpoint
    model/         # Finding, CryptoAsset, Location, Evidence (Pydantic)
    policy/        # loader + evaluator; packs/*.yaml
    risk/          # scoring (0-100, explainable)
    fix/           # tier1 (rewrite), tier2 (LLM patch), tier3 (plan)
    verify/        # sandboxed build/test, KATs
    report/        # SARIF 2.1.0, CycloneDX CBOM, PDF
  cli/             # Typer: scan, fix, report, policy
  api/             # FastAPI backend
  github_app/      # webhooks, check runs, PR creation
  mcp_server/      # pqc_scan, pqc_explain, pqc_fix, pqc_verify, pqc_cbom, pqc_policy
  worker/          # Celery jobs
dashboard/         # Next.js + shadcn/ui
landing/           # marketing site (static export)
rules/
  opengrep/        # detection rules (YAML)
  astgrep/         # rewrite rules (YAML)
  openrewrite/     # Java recipes
benchmarks/        # labelled corpus + scorer
docs/              # PRD, ARCHITECTURE, ACTIONS, TEST-PLAN, etc.
.claude/agents/    # sub-agent definitions
```

## Commands

```bash
# Setup
docker compose up -d db redis        # start services
uv sync                              # install Python deps
cd dashboard && pnpm install         # install frontend deps

# Development
uv run pytest                        # all tests
uv run pytest tests/unit             # unit only
uv run pytest tests/e2e              # end-to-end
uv run cipherqc bench                # run benchmark, report precision/recall
uv run ruff check .                  # lint
uv run ruff format .                 # format
uv run mypy cipherqc                 # type check
cd dashboard && pnpm lint && pnpm build  # frontend

# Run
uv run cipherqc scan . --profile nist-ir-8547 --sarif out.sarif --cbom cbom.json
uv run cipherqc fix . --tier 1
docker compose up                    # full stack (api, worker, dashboard)
```

## Ground rules

1. **Plan first** — write docs before code; open questions go to `docs/ACTIONS.md` under "Blocked".
2. **Small commits** — every module has unit tests; every milestone has e2e tests.
3. **No DIY crypto** — fixes call vetted library APIs only (JDK 24+ KEM, BouncyCastle, OpenSSL 3.5+, Go crypto/mlkem, liboqs, .NET 10).
4. **FIPS-final only** — detect FN-DSA/HQC but never emit them unless policy allows.
5. **No secrets** — redact private keys (path + fingerprint only); secrets from env/secret-manager.
6. **Licence hygiene** — no AGPL linked; GPL as subprocess only; never vendor Semgrep rules.

## Ponytail rules

Ponytail keeps code minimal. Every shortcut gets a `ponytail:` comment naming the upgrade path.

**Ponytail never applies to:** crypto correctness, input validation at trust boundaries, secret handling, sandboxing, accessibility. Those are always done fully.

Run `/ponytail-debt` at milestone end; copy ledger to `docs/ACTIONS.md` under "Deferred".

## Licence rules

| Category | Licences | Usage |
|----------|----------|-------|
| OK to embed | Apache-2.0, MIT, BSD, ISC, MPL-2.0, LGPL-2.1 | Link directly |
| Subprocess only | GPLv2 | testssl.sh with attribution |
| Do not use | AGPL, Semgrep Rules Licence, Elastic 2.0 | Never |

Keep `THIRD_PARTY_NOTICES.md` updated from SBOM.

## Read before touching

| Area | Read first |
|------|------------|
| Detection rules | `docs/POLICIES.md`, `rules/opengrep/README.md` |
| Fix rules | `docs/ARCHITECTURE.md` ADR section, allow-lists in `core/fix/` |
| Policy packs | `docs/POLICIES.md`, CycloneDX 1.6 crypto spec |
| Dashboard | `docs/DESIGN-SYSTEM.md`, `docs/UI-INSPIRATION.md` |
| GitHub App | `docs/ARCHITECTURE.md` sequence diagrams |
| MCP server | `mcp_server/README.md`, tool schemas |
| Benchmarks | `docs/TEST-PLAN.md`, `benchmarks/README.md` |

## Definition of done

- [ ] Code passes lint, type check, all tests
- [ ] Benchmark precision/recall unchanged or improved
- [ ] Docs updated in same commit as behaviour change
- [ ] Security-reviewer approved (no code from reviewer)
- [ ] Lead merged to main
