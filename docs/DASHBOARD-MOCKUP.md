# CipherQC — Dashboard Mockup

ASCII wireframes and detailed specifications for the org dashboard. These serve as the reference implementation target.

---

## Global layout

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ ┌──────┐  CipherQC                        ⌘K Search...        [Org ▾] [👤] │
│ │ LOGO │  Developed by CipherQC                                             │
├─────────┬───────────────────────────────────────────────────────────────────┤
│         │                                                                   │
│ Overview│  ┌─────────────────────────────────────────────────────────────┐ │
│         │  │                                                             │ │
│ Inventory  │                     MAIN CONTENT AREA                       │ │
│         │  │                                                             │ │
│ Risk    │  │                     (varies by screen)                      │ │
│ Queue   │  │                                                             │ │
│         │  │                                                             │ │
│ Fix     │  │                                                             │ │
│ Pipeline│  │                                                             │ │
│         │  │                                                             │ │
│ Compli- │  │                                                             │ │
│ ance    │  │                                                             │ │
│         │  │                                                             │ │
│ Vendors │  └─────────────────────────────────────────────────────────────┘ │
│         │                                                                   │
│ ──────  │                                                                   │
│ Settings│                                                                   │
│         │                                                                   │
└─────────┴───────────────────────────────────────────────────────────────────┘
```

**Side nav:** 200px collapsed to 64px (icons only). Active item has teal left border.

**Top bar:** 56px height. Logo left, command palette center, org switcher and profile right.

**Branding:** "Developed by CipherQC" appears subtly under logo or in footer.

---

## 1. Overview screen

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Overview                                                    Profile: NIST ▾ │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────┐│
│ │   READINESS     │ │  OPEN FINDINGS  │ │  FIXES IN       │ │ DAYS TO     ││
│ │                 │ │                 │ │  PROGRESS       │ │ DEADLINE    ││
│ │     47%         │ │      234        │ │       12        │ │    1,461    ││
│ │   ━━━━━░░░░░    │ │  ↓ 15 vs last   │ │  ↑ 3 this week  │ │  (Dec 2030) ││
│ │                 │ │     week        │ │                 │ │             ││
│ └─────────────────┘ └─────────────────┘ └─────────────────┘ └─────────────┘│
│                                                                             │
│ ┌───────────────────────────────────┐ ┌─────────────────────────────────┐  │
│ │ FINDINGS BY SEVERITY              │ │ FINDINGS BY LAYER               │  │
│ │                                   │ │                                 │  │
│ │ Critical ████████░░░░░░░░░  18    │ │ Code        ████████████  142   │  │
│ │ High     ████████████░░░░░  52    │ │ Config      ████░░░░░░░░   38   │  │
│ │ Medium   ██████████████░░░  89    │ │ Certs       ███░░░░░░░░░   28   │  │
│ │ Low      ██████████████████ 75    │ │ Deps        ██░░░░░░░░░░   18   │  │
│ │                                   │ │ Protocol    █░░░░░░░░░░░    8   │  │
│ └───────────────────────────────────┘ └─────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ FINDINGS TREND (last 90 days)                                         │  │
│ │                                                                       │  │
│ │ 300│    •                                                             │  │
│ │    │   • •                                                            │  │
│ │ 250│  •   •••                                                         │  │
│ │    │ •       ••••                                                     │  │
│ │ 200│            ••••••••••••••                                        │  │
│ │    └──────────────────────────────────────────────────────────────    │  │
│ │      Sep        Oct         Nov         Dec                           │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ TOP REPOS BY RISK                                              View all│  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ payment-service    ████████████████████  87  │ 12 Critical, 23 High   │  │
│ │ auth-gateway       ████████████████░░░░  72  │  5 Critical, 18 High   │  │
│ │ customer-api       ██████████████░░░░░░  64  │  1 Critical, 15 High   │  │
│ │ mobile-backend     ████████████░░░░░░░░  52  │  0 Critical, 12 High   │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

**KPI cards:** 4 across. Each shows metric, trend vs. previous period, optional sparkline.

**Charts:** Bar charts for categorical data, line chart for trends. Direct labels, no legends needed.

---

## 2. Risk Queue screen

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Risk Queue                                           Profile: NIST ▾ │ 234 │
├─────────────────────────────────────────────────────────────────────────────┤
│ ┌─ Filters ─────────────────────────────────────────────────────────────┐  │
│ │ Severity: [All ▾]  Layer: [All ▾]  Repo: [All ▾]  Status: [Open ▾]   │  │
│ │ Search: [________________________________]                   [Clear] │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────┬───────────────────┐  │
│ │ FINDINGS                              Sort: Risk ▾│ DETAIL            │  │
│ ├───────────────────────────────────────────────────┤                   │  │
│ │ ○ │ 92 │ CRIT │ RSA-2048 Key Generation          │ Finding #1847     │  │
│ │   │    │      │ payment-service/src/crypto/keys.java:47              │  │
│ │   │    │      │ Code • Key establishment • Prod   │                   │  │
│ ├───────────────────────────────────────────────────┤ ┌───────────────┐ │  │
│ │ ○ │ 89 │ CRIT │ ECDH P-256 Key Agreement         │ │ Risk Score    │ │  │
│ │   │    │      │ auth-gateway/lib/session.py:112   │ │     92        │ │  │
│ │   │    │      │ Code • Key establishment • Prod   │ │ ━━━━━━━━━━━░  │ │  │
│ ├───────────────────────────────────────────────────┤ └───────────────┘ │  │
│ │ ● │ 87 │ CRIT │ RSA-OAEP Key Transport           │                   │  │
│ │   │    │      │ payment-service/src/encrypt.java:23 (selected)       │  │
│ │   │    │      │ Code • Key establishment • Prod   │ CONTRIBUTING      │  │
│ ├───────────────────────────────────────────────────┤ FACTORS           │  │
│ │ ○ │ 85 │ CRIT │ ECDSA secp256k1 Signature        │                   │  │
│ │   │    │      │ blockchain-svc/sign.go:89         │ • Usage: key     │  │
│ │   │    │      │ Code • Signature • Prod           │   establishment  │  │
│ ├───────────────────────────────────────────────────┤   (+40)          │  │
│ │ ○ │ 78 │ HIGH │ nginx ssl_ecdh_curve             │ • Exposure:      │  │
│ │   │    │      │ infra/nginx/ssl.conf:12           │   internet (+20) │  │
│ │   │    │      │ Config • Protocol • Prod          │ • Lifetime:      │  │
│ ├───────────────────────────────────────────────────┤   >10 years (+20)│  │
│ │ ○ │ 72 │ HIGH │ OpenSSH KexAlgorithms            │ • Cert expires   │  │
│ │   │    │      │ ansible/sshd.conf:34              │   after deadline │  │
│ │   │    │      │ Config • Protocol • Prod          │   (+10)          │  │
│ ├───────────────────────────────────────────────────┤                   │  │
│ │                                                   │ ─────────────────│  │
│ │  Showing 1-20 of 234        [< 1 2 3 ... 12 >]   │                   │  │
│ └───────────────────────────────────────────────────┤ CODE SNIPPET      │  │
│                                                     │                   │  │
│                                                     │ ```java           │  │
│                                                     │ 23│ Cipher c =   │  │
│                                                     │   │   Cipher.get │  │
│                                                     │   │   Instance(  │  │
│                                                     │   │   "RSA/ECB/  │  │
│                                                     │   │   OAEPWith   │  │
│                                                     │   │   SHA-256");│  │
│                                                     │ ```               │  │
│                                                     │                   │  │
│                                                     │ POLICY VIOLATION  │  │
│                                                     │ NIST IR 8547      │  │
│                                                     │ Deadline: 2035    │  │
│                                                     │ "RSA for key      │  │
│                                                     │ transport shall   │  │
│                                                     │ not be used..."   │  │
│                                                     │                   │  │
│                                                     │ RECOMMENDED FIX   │  │
│                                                     │ Tier 2 (LLM)      │  │
│                                                     │ → ML-KEM-768 +    │  │
│                                                     │   HKDF + AES-GCM  │  │
│                                                     │                   │  │
│                                                     │ ┌───────────────┐ │  │
│                                                     │ │ Generate Fix  │ │  │
│                                                     │ │      PR       │ │  │
│                                                     │ └───────────────┘ │  │
│                                                     │                   │  │
│                                                     │ [Accept Risk]     │  │
│                                                     └───────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

**List columns:** Checkbox, Risk score, Severity chip, Title, Location, Tags (layer, usage, reachability)

**Detail panel:** 400px slide-out. Shows risk breakdown, code snippet with syntax highlighting, policy citation, fix recommendation, action buttons.

**"Generate Fix PR" button:** Primary teal button. Opens confirmation dialog with fix tier and estimated changes.

---

## 3. Fix Pipeline screen

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Fix Pipeline                                                        12 open │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│ ┌─ Status filter ───────────────────────────────────────────────────────┐  │
│ │ [All] [Drafted: 3] [Testing: 2] [In Review: 5] [Merged: 47] [Failed: 2]│  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ PR #1234: Migrate RSA key transport to ML-KEM                         │  │
│ │ payment-service • Tier 2 • 3 findings                      2 hours ago│  │
│ │                                                                       │  │
│ │ ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐                      │  │
│ │ │  ●  │───│  ●  │───│  ●  │───│  ○  │───│  ○  │                      │  │
│ │ │Draft│   │Build│   │Test │   │Review   │Merge│                      │  │
│ │ └─────┘   └─────┘   └─────┘   └─────┘   └─────┘                      │  │
│ │                       ▲                                               │  │
│ │                    current                                            │  │
│ │                                                                       │  │
│ │ Tests: 14 passed, 0 failed • KAT: ✓ Wycheproof ML-KEM                │  │
│ │ Size impact: +2.4KB ciphertext, DB column OK                          │  │
│ │                                                                       │  │
│ │ [View PR ↗] [View Diff] [Rollback]                                   │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ PR #1231: Update nginx TLS groups for PQC                             │  │
│ │ infra • Tier 1 • 1 finding                                 1 day ago  │  │
│ │                                                                       │  │
│ │ ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐                      │  │
│ │ │  ●  │───│  ●  │───│  ●  │───│  ●  │───│  ○  │                      │  │
│ │ │Draft│   │Build│   │Test │   │Review   │Merge│                      │  │
│ │ └─────┘   └─────┘   └─────┘   └─────┘   └─────┘                      │  │
│ │                               ▲                                       │  │
│ │                            current                                    │  │
│ │                                                                       │  │
│ │ Awaiting review from @security-team                                   │  │
│ │                                                                       │  │
│ │ [View PR ↗] [View Diff]                                              │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ Issue #89: Migration plan for HSM key material                        │  │
│ │ payment-service • Tier 3 • 1 finding                       3 days ago │  │
│ │                                                                       │  │
│ │ ⚠️ Tier 3: Manual migration required                                  │  │
│ │                                                                       │  │
│ │ Owner: @crypto-team • Deadline: 2027-01-01 (CNSA 2.0)                │  │
│ │                                                                       │  │
│ │ [View Issue ↗] [Update Status]                                       │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

**Progress stepper:** Visual pipeline showing Draft → Build → Test → Review → Merge states.

**Status chips:** Teal for complete steps, gray outline for pending, orange for in-progress.

**Tier 3 items:** Shown differently (warning style, links to issue not PR).

---

## 4. Compliance screen

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Compliance                                                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│ ┌─ Profile selector ────────────────────────────────────────────────────┐  │
│ │ [● NIST IR 8547] [ CNSA 2.0 ] [ EU Roadmap ] [● India DST]           │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ══════════════════════════════════════════════════════════════════════════ │
│ NIST IR 8547                                              Deadline: 2035   │
│ ══════════════════════════════════════════════════════════════════════════ │
│                                                                             │
│ ┌─────────────────┐ ┌─────────────────────────────────────────────────────┐│
│ │   READINESS     │ │  PROGRESS BY CATEGORY                               ││
│ │                 │ │                                                     ││
│ │      47%        │ │  Key establishment  ████████░░░░░░░░░░░░  38%      ││
│ │   ━━━━━░░░░░    │ │  Signatures         ██████████░░░░░░░░░░  45%      ││
│ │                 │ │  Hashing            ████████████████████  100%     ││
│ │  On track for   │ │  Config/Protocol    ██████████████░░░░░░  62%      ││
│ │  2030 target    │ │  Certificates       ████████████░░░░░░░░  52%      ││
│ │                 │ │                                                     ││
│ └─────────────────┘ └─────────────────────────────────────────────────────┘│
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ DEADLINE TIMELINE                                                     │  │
│ │                                                                       │  │
│ │ 2024    2026    2028    2030    2032    2034    2036                 │  │
│ │   │       │       │       │       │       │       │                   │  │
│ │   ●───────────────────────●───────────────────────●                   │  │
│ │   │                       │                       │                   │  │
│ │ Today                 Deprecated              Disallowed              │  │
│ │ (47% ready)           (target: 80%)           (target: 100%)          │  │
│ │                                                                       │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ ACCEPTED RISKS                                                 3 items│  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ Finding #892 • HSM firmware RSA • Owner: @crypto-team                 │  │
│ │ Accepted until: 2027-06-30 • Reason: Vendor roadmap pending           │  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ Finding #743 • Legacy API ECDSA • Owner: @platform-team               │  │
│ │ Accepted until: 2026-12-31 • Reason: Deprecation in progress          │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ EXPORT                                                                │  │
│ │                                                                       │  │
│ │ [📄 Download PDF Report]  [📦 Download CBOM (CycloneDX)]             │  │
│ │                                                                       │  │
│ │ Report includes: Executive summary, findings by severity, fix status, │  │
│ │ accepted risks, methodology, CBOM reference                           │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

**Profile tabs:** Toggle between compliance standards. Active profiles show filled bullet.

**Readiness gauge:** Large percentage with progress bar and status message.

**Timeline:** Visual representation of key dates with current position marked.

---

## 5. Inventory screen (CBOM Explorer)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Inventory                                                       1,247 assets│
├─────────────────────────────────────────────────────────────────────────────┤
│ ┌─ Filters ─────────────────────────────────────────────────────────────┐  │
│ │ Type: [All ▾]  Algorithm: [All ▾]  Repo: [All ▾]  PQC Status: [All ▾]│  │
│ │ Search: [________________________________]                   [Clear] │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌─ View ────────────────────────────────────────────────────────────────┐  │
│ │ [● By Algorithm] [ By Repository ] [ Certificates ] [ Dependencies ] │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ ALGORITHM          │ COUNT │ PQC STATUS      │ REPOS                  │  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ ▼ RSA              │   312 │ 🔴 Vulnerable   │ 23 repos               │  │
│ │   ├─ RSA-2048      │   245 │ 🔴 Vulnerable   │                        │  │
│ │   ├─ RSA-4096      │    52 │ 🔴 Vulnerable   │                        │  │
│ │   └─ RSA-1024      │    15 │ ⚠️ Weak         │                        │  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ ▼ ECDSA            │   189 │ 🔴 Vulnerable   │ 18 repos               │  │
│ │   ├─ P-256         │   142 │ 🔴 Vulnerable   │                        │  │
│ │   ├─ P-384         │    31 │ 🔴 Vulnerable   │                        │  │
│ │   └─ secp256k1     │    16 │ 🔴 Vulnerable   │                        │  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ ▶ ECDH             │   156 │ 🔴 Vulnerable   │ 15 repos               │  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ ▶ AES              │   423 │ 🟢 Safe         │ 42 repos               │  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ ▶ SHA-256/384/512  │   312 │ 🟢 Safe         │ 38 repos               │  │
│ ├───────────────────────────────────────────────────────────────────────┤  │
│ │ ▼ ML-KEM           │    12 │ 🟢 PQC          │ 2 repos                │  │
│ │   ├─ ML-KEM-768    │     8 │ 🟢 PQC          │                        │  │
│ │   └─ ML-KEM-1024   │     4 │ 🟢 PQC          │                        │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ CERTIFICATE EXPIRY                                                    │  │
│ │                                                                       │  │
│ │ Expiring in <30 days   ████  4   [View]                              │  │
│ │ Expiring in 30-90 days ██████████  12  [View]                        │  │
│ │ Expires after deadline ████████████████████  28  [View]              │  │
│ │                                                                       │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

**Tree view:** Expandable rows grouped by algorithm family.

**PQC status chips:** 🟢 Safe/PQC, 🔴 Vulnerable, ⚠️ Weak (classically broken).

**Certificate expiry section:** Visual bars with counts and quick-filter links.

---

## 6. Settings screen

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Settings                                                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│ ┌─ Tabs ────────────────────────────────────────────────────────────────┐  │
│ │ [● General] [ Policy ] [ Risk Weights ] [ Repositories ] [ Team ]    │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ ══════════════════════════════════════════════════════════════════════════ │
│ GENERAL SETTINGS                                                           │
│ ══════════════════════════════════════════════════════════════════════════ │
│                                                                             │
│ Organization name                                                           │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ Acme Financial Services                                               │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ Default policy profile                                                      │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ NIST IR 8547                                                      ▾  │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ Data retention (on-prem only)                                               │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ 6 months                                                          ▾  │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│ Scan results older than this will be automatically deleted.                 │
│ Range: 3-9 months per contract.                                            │
│                                                                             │
│ Auto-fix settings                                                           │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ ☑ Enable Tier 1 auto-fixes (deterministic)                           │  │
│ │ ☑ Enable Tier 2 auto-fixes (LLM-drafted, requires verification)      │  │
│ │ ☐ Auto-create Tier 3 issues (migration plans)                        │  │
│ │                                                                       │  │
│ │ Max open fix PRs per repo: [  5  ]                                   │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│ PR check behavior                                                           │
│ ┌───────────────────────────────────────────────────────────────────────┐  │
│ │ Fail PR check on: [Critical findings only ▾]                         │  │
│ │                                                                       │  │
│ │ Options: Critical only, High and above, All findings, Never fail     │  │
│ └───────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│                                              [Cancel] [Save Changes]        │
└─────────────────────────────────────────────────────────────────────────────┘
```

**Tabs:** General, Policy, Risk Weights, Repositories, Team

**Data retention:** Dropdown with 3-9 month options (contract-dependent).

---

## Responsive breakpoints

| Breakpoint | Width | Behavior |
|------------|-------|----------|
| Desktop | ≥1280px | Full side nav + detail panel |
| Tablet | 768-1279px | Collapsed nav, detail as overlay |
| Mobile | <768px | Bottom nav, full-screen views |

---

## Interaction patterns

### Command palette (⌘K)

```
┌───────────────────────────────────────────────────────┐
│ 🔍 Search repos, findings, actions...                 │
├───────────────────────────────────────────────────────┤
│ RECENT                                                │
│   ↩ payment-service                                   │
│   ↩ Finding #1847: RSA-2048 Key Generation           │
├───────────────────────────────────────────────────────┤
│ ACTIONS                                               │
│   ⚡ Run scan on current repo                         │
│   📄 Export compliance report                         │
│   ⚙️ Open settings                                    │
└───────────────────────────────────────────────────────┘
```

### Toast notifications

```
┌─────────────────────────────────────────┐
│ ✓ Fix PR #1234 created successfully     │  ← Success (teal)
│   payment-service • 3 findings fixed    │
│                                    [×]  │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ ⚠ Scan completed with warnings          │  ← Warning (orange)
│   2 files could not be parsed           │
│                              [Details]  │
└─────────────────────────────────────────┘
```

---

## Branding placement

**"Developed by CipherQC"** appears in:
1. Subtle text under logo in side nav
2. Footer of PDF compliance reports
3. PR body template: "Generated by [CipherQC](https://cipherqc.dev)"
4. SARIF output: `tool.driver.name: "CipherQC"`

---

*Last updated: 2026-12-08*
