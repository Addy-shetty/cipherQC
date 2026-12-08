# CipherQC

**Find quantum-vulnerable cryptography. Ship tested fixes.**

CipherQC scans your code, config, certificates, and dependencies for RSA, ECC, and other algorithms that quantum computers will break. It ranks findings by compliance deadlines and opens pull requests that migrate to post-quantum cryptography (ML-KEM, ML-DSA).

> Developed by CipherQC

## Quick start

```bash
# Install
pip install cipherqc

# Scan a repository
cipherqc scan . --profile nist-ir-8547 --sarif findings.sarif

# Generate fixes (Tier 1 deterministic)
cipherqc fix . --tier 1

# Run benchmark
cipherqc bench
```

## Features

- **CLI** (`cipherqc`) — Works offline in any CI
- **GitHub App** — Scans PRs, posts SARIF, opens fix PRs
- **MCP Server** — Tools for AI coding agents (Claude Code, Cursor)
- **Dashboard** — Org inventory, risk queue, compliance reports

## Compliance profiles

| Profile | Key dates |
|---------|-----------|
| NIST IR 8547 | Deprecated 2030, disallowed 2035 |
| CNSA 2.0 | Acquisition gate 1 Jan 2027 |
| EU Roadmap | High-risk 2030, complete 2035 |
| India DST | Foundations 2028, high-priority 2030 |

## Development

```bash
# Setup
uv sync

# Run tests
uv run pytest

# Lint
uv run ruff check .
uv run ruff format .

# Type check
uv run mypy cipherqc

# Run API locally
docker compose up db redis
uv run uvicorn cipherqc.api.main:app --reload

# Run full stack
docker compose up
```

## Architecture

```
cipherqc/
  core/
    discover/   # Detection adapters (cbomkit, opengrep, config, certs, deps)
    model/      # Pydantic models (CryptoAsset, Finding, Policy)
    policy/     # Policy profiles (NIST, CNSA, EU, India)
    risk/       # Risk scoring (0-100, explainable)
    fix/        # Fix engine (T1 rewrite, T2 LLM, T3 plan)
    verify/     # Sandboxed verification
    report/     # SARIF, CBOM, PDF
  cli/          # Typer CLI
  api/          # FastAPI backend
  github_app/   # Webhook handlers
  mcp_server/   # MCP tools for AI agents
  worker/       # Celery jobs
dashboard/      # Next.js dashboard
landing/        # Marketing site
```

## License

Apache-2.0

## Security

Report vulnerabilities to security@cipherqc.dev (placeholder).

---

*Built with care for the post-quantum future.*
