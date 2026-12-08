# CipherQC — Architecture

## Overview

```mermaid
flowchart LR
    subgraph Inputs
        R[Repo code]
        C[Config files]
        X[Certificates]
        D[Dependencies]
        E[TLS endpoints]
    end

    subgraph Discover
        CB[cbomkit adapter]
        OG[opengrep adapter]
        CF[config parser]
        CT[cert parser]
        DP[deps checker]
        TE[tls probe]
    end

    subgraph Core
        CBOM[(CBOM Graph<br/>CycloneDX 1.6)]
        POL[Policy Engine]
        RISK[Risk Scorer]
        FIX[Fix Engine]
        VER[Verify]
    end

    subgraph Outputs
        SARIF[SARIF 2.1.0]
        CBOMOUT[CBOM Export]
        PR[GitHub PRs]
        PDF[PDF Report]
        DASH[Dashboard]
        MCP[MCP Tools]
    end

    R --> CB & OG
    C --> CF
    X --> CT
    D --> DP
    E --> TE

    CB & OG & CF & CT & DP & TE --> CBOM
    CBOM --> POL --> RISK --> FIX --> VER --> SARIF & CBOMOUT & PR & PDF & DASH & MCP
```

## Components

### Discover (`cipherqc/core/discover/`)

Adapters that ingest crypto usage from various sources into a unified CBOM:

| Adapter | Tool/Method | Licence | Covers |
|---------|-------------|---------|--------|
| `cbomkit` | PQCA cbomkit-action (Docker) | Apache-2.0 | Java, Python, Go |
| `theia` | PQCA cbomkit-theia (Docker) | Apache-2.0 | Container images, certs, configs |
| `opengrep` | Opengrep engine + our rules | LGPL-2.1 | JS/TS, C#, C/C++, Rust, PHP, Ruby, Kotlin |
| `config` | Tree-sitter/HCL parsers | — | nginx, sshd, java.security, Terraform |
| `certs` | Python cryptography lib | Apache-2.0 | PEM, DER, PKCS#12, JKS |
| `deps` | cdxgen + version map | Apache-2.0 | Crypto lib versions |
| `tls_endpoint` | testssl.sh (subprocess) | GPLv2 | Live TLS probing |

### Model (`cipherqc/core/model/`)

Pydantic models mapping to CycloneDX 1.6 crypto properties:

- `CryptoAsset`: algorithm, certificate, protocol, key material
- `Finding`: asset + location + layer + usage + reachability + risk
- `Location`: file, line, column, snippet fingerprint
- `Evidence`: raw snippet, tool provenance

### Policy (`cipherqc/core/policy/`)

YAML policy packs in `packs/*.yaml`. Each rule:
- `id`: unique identifier
- `matches`: asset predicates (algorithm, key size, curve, etc.)
- `severity`: Critical/High/Medium/Low
- `deadline`: ISO date
- `allowed_replacements`: list of acceptable PQC algorithms
- `hybrid_allowed`: boolean
- `citation`: document reference

### Risk (`cipherqc/core/risk/`)

Score 0–100 with explainable factors:

```python
score = (
    usage_weight[finding.usage]           # 10-40
    + exposure_weight[finding.exposure]   # 5-20
    + lifetime_weight[finding.lifetime]   # 6-20
    + (15 if classically_broken else 0)
    + (10 if cert_expires_after_deadline else 0)
) * reachability_multiplier[finding.reachability]  # 0.2-1.0

score = min(score, 100)
```

### Fix (`cipherqc/core/fix/`)

Three tiers:

| Tier | Method | Scope | Output |
|------|--------|-------|--------|
| T1 | ast-grep/OpenRewrite rules | Config, simple code patterns | Deterministic diff |
| T2 | LLM patch + verify | Code-level crypto calls | Tested diff or downgrade |
| T3 | Plan generator | HSM, PKI, stored data | GitHub issue |

### Verify (`cipherqc/core/verify/`)

- Sandboxed container (no network, resource limits)
- Run repo's build + tests
- Run Wycheproof/ACVP KATs for generated code
- Size checks for key/signature expansion

### Report (`cipherqc/core/report/`)

- SARIF 2.1.0 with stable fingerprints
- CycloneDX 1.6 CBOM
- PDF compliance report (WeasyPrint)

## Data model

```mermaid
erDiagram
    Organisation ||--o{ Repository : has
    Repository ||--o{ Scan : has
    Scan ||--o{ Finding : produces
    Finding ||--o{ PolicyViolation : has
    Finding }o--|| CryptoAsset : references
    Finding }o--o| Fix : resolved_by
    CryptoAsset ||--|| Location : at
    PolicyProfile ||--o{ PolicyRule : contains
    PolicyViolation }o--|| PolicyRule : violates

    Organisation {
        uuid id PK
        string name
        string github_org
        jsonb settings
    }

    Repository {
        uuid id PK
        uuid org_id FK
        string name
        string default_branch
        jsonb tags
    }

    Scan {
        uuid id PK
        uuid repo_id FK
        string commit_sha
        timestamp started_at
        timestamp finished_at
        jsonb tool_versions
        jsonb cbom
    }

    CryptoAsset {
        uuid id PK
        string asset_type
        string algorithm
        string primitive
        int key_size
        string curve
        string oid
        int nist_quantum_level
    }

    Location {
        uuid id PK
        string file_path
        int line
        int column
        string snippet_hash
    }

    Finding {
        uuid id PK
        uuid scan_id FK
        uuid asset_id FK
        uuid location_id FK
        string layer
        string usage
        string reachability
        string rule_id
        int risk_score
        string status
        string fix_tier
        string fingerprint
    }

    PolicyViolation {
        uuid id PK
        uuid finding_id FK
        string rule_id
        string severity
        date deadline
    }

    Fix {
        uuid id PK
        uuid[] finding_ids
        string branch
        int pr_number
        string pr_url
        text diff
        text tests_added
        jsonb verification_log
        text rollback_note
    }

    PolicyProfile {
        string name PK
        string version
    }

    PolicyRule {
        string id PK
        string profile_name FK
        jsonb matches
        string severity
        date deadline
        string[] allowed_replacements
        boolean hybrid_allowed
        string citation
    }
```

## Sequence diagrams

### PR scan flow

```mermaid
sequenceDiagram
    participant GH as GitHub
    participant App as GitHub App
    participant W as Worker
    participant DB as Database

    GH->>App: pull_request webhook
    App->>App: Verify signature
    App->>W: Enqueue scan job
    W->>GH: Clone diff
    W->>W: Run discover adapters
    W->>W: Evaluate policy
    W->>W: Score risk
    W->>DB: Store findings
    W->>GH: Create check run
    W->>GH: Post comment (if new Critical)
    W->>GH: Upload SARIF
```

### Default branch scan + fix PR

```mermaid
sequenceDiagram
    participant GH as GitHub
    participant App as GitHub App
    participant W as Worker
    participant LLM as LLM API
    participant DB as Database

    GH->>App: push webhook (default branch)
    App->>W: Enqueue full scan
    W->>GH: Clone repo
    W->>W: Run all discover adapters
    W->>W: Merge into CBOM
    W->>W: Evaluate policy + score
    W->>DB: Store scan + findings
    
    loop For each finding group
        W->>W: Check fix tier
        alt Tier 1
            W->>W: Apply rewrite rule
        else Tier 2
            W->>LLM: Generate patch
            W->>W: Verify (build, test, KAT)
            alt Verify fails
                W->>W: Retry (max 2)
                W->>W: Downgrade to Tier 3
            end
        else Tier 3
            W->>W: Generate migration plan
            W->>GH: Create issue
        end
        W->>GH: Create fix PR
        W->>DB: Store fix record
    end
    
    W->>GH: Upload SARIF
```

### MCP pqc_fix flow

```mermaid
sequenceDiagram
    participant Agent as AI Agent
    participant MCP as MCP Server
    participant Core as Core Engine

    Agent->>MCP: pqc_fix(finding_id, max_tier=2)
    MCP->>Core: load finding from memory
    Core->>Core: Determine fix tier
    alt Tier 1
        Core->>Core: Apply rewrite rule
        Core-->>MCP: Return diff + tests
    else Tier 2
        Core->>Core: Call LLM patcher
        Core->>Core: Validate patch
        Core-->>MCP: Return diff + tests
    else Tier 3
        Core->>Core: Generate plan
        Core-->>MCP: Return plan markdown
    end
    MCP-->>Agent: Structured response
    Note over Agent: Agent applies diff if approved
```

### Dashboard compliance export

```mermaid
sequenceDiagram
    participant U as User
    participant D as Dashboard
    participant API as FastAPI
    participant DB as Database

    U->>D: Select profile, click Export
    D->>API: GET /orgs/{id}/compliance?profile=india-dst&format=pdf
    API->>API: Check user role
    API->>DB: Query findings, fixes
    API->>API: Calculate readiness %
    API->>API: Render PDF (WeasyPrint)
    API-->>D: PDF bytes
    D-->>U: Download file
```

## Trust boundaries and threat model

```
┌─────────────────────────────────────────────────────────────────┐
│                        UNTRUSTED                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ Repo content │  │ User input   │  │ Webhook body │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     TRUST BOUNDARY                              │
│  • Webhook signature verification                               │
│  • Input validation (Pydantic)                                  │
│  • Repo content treated as data, never executed                 │
│  • LLM prompts delimit untrusted content                        │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                        TRUSTED                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ Core engine  │  │ Database     │  │ API secrets  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

**Threats mitigated:**

| Threat | Mitigation |
|--------|------------|
| Malicious repo content | Sandboxed scanners, no eval/exec of content |
| Prompt injection via code | Delimiter tokens, ignore instructions in content |
| Webhook forgery | HMAC signature verification |
| Tenant data leak | org_id on every row, row-level API checks |
| Secret exposure | Env-only secrets, redact private keys in output |
| Dependency confusion | Pinned deps, SBOM, licence audit |

---

## ADRs

### ADR-001: Use CycloneDX 1.6 as internal CBOM format

**Status:** Accepted

**Context:** Need a standard format for crypto inventory that auditors recognize.

**Decision:** Use CycloneDX 1.6 with crypto properties extension as the canonical internal format. Store as JSONB in Postgres for flexible querying.

**Consequences:** 
- (+) Standards-compliant output without conversion
- (+) JSONB allows complex queries
- (-) Larger storage than normalized-only approach

---

### ADR-002: Scanners run as Docker containers

**Status:** Accepted

**Context:** CBOMkit and Opengrep have different runtimes (Java, Go). Need isolation.

**Decision:** Each scanner runs in its own container with resource limits, no host mounts, restricted network.

**Consequences:**
- (+) Clean isolation, reproducible
- (+) Easy to add new scanners
- (-) Container overhead per scan
- (-) Requires Docker in CI

---

### ADR-003: LLM patches require verification gate

**Status:** Accepted

**Context:** LLM-generated code can be subtly wrong, especially for crypto.

**Decision:** All Tier 2 patches must pass: (1) repo build, (2) repo tests, (3) Wycheproof/ACVP KATs if applicable. Failures downgrade to Tier 3 after 2 retries.

**Consequences:**
- (+) High confidence in merged fixes
- (-) Lower Tier 2 throughput
- (-) Need maintained KAT suite

---

### ADR-004: Configurable data retention (3-9 months)

**Status:** Accepted

**Context:** On-prem customers have different regulatory requirements for how long scan results must be retained.

**Decision:** Scan result retention is configurable per organization in settings, with a range of 3-9 months as allowed by contract. Cloud-hosted default is 6 months. Automatic purge job runs nightly.

**Consequences:**
- (+) Flexibility for regulated customers
- (+) Reduced storage costs for short-retention orgs
- (-) Need purge job and retention enforcement
- (-) Cannot restore data after purge

---

### ADR-005: MCP tools keep `pqc_` prefix with CipherQC branding

**Status:** Accepted

**Context:** MCP tools need a naming convention. `pqc_` is descriptive of function; `cipherqc_` would match product name.

**Decision:** Keep `pqc_` prefix (clear, established). Brand CipherQC via:
- SARIF `tool.driver.name: "CipherQC"`
- PR body footer: "Generated by CipherQC"
- Dashboard: "Developed by CipherQC" under logo
- PDF reports: CipherQC branding in header/footer

**Consequences:**
- (+) Tool names describe function
- (+) Branding in user-facing outputs
- (-) Slight disconnect between tool prefix and product name

---

*Add new ADRs below as `ADR-NNN: Title`*
