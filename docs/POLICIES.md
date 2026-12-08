# CipherQC — Policy Packs

Human-readable documentation of each compliance policy pack. Policy packs are YAML files in `cipherqc/core/policy/packs/`.

---

## Overview

CipherQC evaluates findings against policy profiles to determine severity and deadlines. Each profile represents a compliance standard's requirements for cryptographic migration.

| Profile | Source | Key dates |
|---------|--------|-----------|
| `nist-ir-8547` | NIST IR 8547 | Deprecated 2030, disallowed 2035 |
| `cnsa-2.0` | NSA CNSA 2.0 | Acquisition gate 1 Jan 2027 |
| `eu-roadmap` | ENISA recommendations | High-risk 2030, complete 2035 |
| `india-dst` | DST National Quantum Mission | Foundations 2028, high-priority 2030 |

---

## NIST IR 8547 (US Federal)

**Source:** [NIST IR 8547: Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/ipd)

**Summary:** Establishes a timeline for US federal systems to transition from quantum-vulnerable cryptography to NIST-approved post-quantum algorithms.

### Timeline

| Milestone | Date |
|-----------|------|
| Standards finalized | 2024 |
| Deprecated | 2030 |
| Disallowed | 2035 |

### Rules

| Algorithm class | Status | Allowed replacements | Hybrid OK? |
|-----------------|--------|---------------------|------------|
| RSA (all) | Deprecated 2030, disallowed 2035 | ML-DSA, SLH-DSA (signatures); ML-KEM (key establishment) | Yes |
| ECDSA, EdDSA | Deprecated 2030, disallowed 2035 | ML-DSA, SLH-DSA | Yes |
| ECDH, X25519, X448 | Deprecated 2030, disallowed 2035 | ML-KEM | Yes |
| DH (finite field) | Deprecated 2030, disallowed 2035 | ML-KEM | Yes |
| DSA | Deprecated 2030, disallowed 2035 | ML-DSA | Yes |
| AES-128 | No restriction | — | — |
| AES-256 | No restriction | — | — |
| SHA-256 | No restriction | — | — |
| SHA-384, SHA-512 | No restriction | — | — |
| SHA-1 (non-HMAC) | Disallowed now | SHA-256+ | — |
| MD5 | Disallowed now | SHA-256+ | — |

### Citation

> "NIST recommends that organizations begin planning for cryptographic agility and prioritize the transition of their most critical systems." — NIST IR 8547, Section 3.1

---

## CNSA 2.0 (NSS/DoD)

**Source:** [NSA Commercial National Security Algorithm Suite 2.0](https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF)

**Summary:** Mandatory requirements for National Security Systems. More restrictive than NIST general guidance.

### Timeline

| Milestone | Date |
|-----------|------|
| Software/firmware signing (new) | Immediately |
| NSS acquisition preference | 1 Jan 2027 |
| NSS key establishment mandate | 2030 |
| NSS signatures mandate | 2033 |

### Algorithm requirements

| Use case | Required | Notes |
|----------|----------|-------|
| Key establishment | ML-KEM-1024 | Pure PQC, no hybrid |
| Signatures | ML-DSA-87 | 192-bit security level |
| Symmetric | AES-256 only | AES-128 not allowed |
| Hash | SHA-384 minimum | SHA-256 not allowed for most uses |
| Curves (interim) | P-384 or P-521 only | P-256 not allowed |

### Rules

| Algorithm | CNSA 2.0 status | Deadline |
|-----------|-----------------|----------|
| RSA (any size) | Not allowed | 2027-01-01 (acquisition) |
| ECDSA P-256 | Not allowed | 2027-01-01 |
| ECDSA P-384/P-521 | Interim allowed | 2033 |
| AES-128 | Not allowed | Immediately |
| SHA-256 | Restricted | Use SHA-384+ |
| ML-KEM-768 | Not sufficient | Use ML-KEM-1024 |
| ML-DSA-65 | Not sufficient | Use ML-DSA-87 |

### Citation

> "CNSA 2.0 requires quantum-resistant algorithms for all classified communication by 2033. Procurement of CNSA 2.0 compliant solutions should begin immediately." — NSA CNSA 2.0 FAQ

---

## EU Roadmap

**Source:** [ENISA Post-Quantum Cryptography Report](https://www.enisa.europa.eu/publications/post-quantum-cryptography-current-state-and-quantum-mitigation)

**Summary:** Recommendations for EU member states and critical infrastructure operators.

### Timeline

| Milestone | Date |
|-----------|------|
| Inventory complete | 2025 |
| High-risk systems migrated | 2030 |
| All systems migrated | 2035 |

### Rules

| Priority | Systems | Deadline |
|----------|---------|----------|
| Highest | Long-term secrets, critical infrastructure | 2030 |
| High | Financial services, healthcare | 2030 |
| Medium | General enterprise | 2033 |
| Standard | Low-sensitivity applications | 2035 |

### Citation

> "ENISA recommends that organisations start their crypto-inventory activities immediately and begin transition planning for critical systems." — ENISA PQC Report, Executive Summary

---

## India DST (National Quantum Mission)

**Source:** [Department of Science & Technology — National Quantum Mission](https://dst.gov.in/national-quantum-mission)

**Summary:** India's roadmap for quantum technology adoption and cryptographic transition, with specific requirements for CERT-In CBOM compliance.

### Timeline

| Milestone | Sector | Date |
|-----------|--------|------|
| Critical Information Infrastructure | Government, defence | 2029 |
| Enterprise foundations | BFSI, large enterprises | 2028 |
| High-priority systems | Internet-facing, PII | 2030 |
| Complete migration | All systems | 2033 |

### CERT-In CBOM requirements

Regulated entities must maintain and submit Cryptographic Bill of Materials (CBOM) demonstrating:
- Complete inventory of cryptographic assets
- Risk assessment per asset
- Migration plan with deadlines
- Evidence of PQC adoption progress

### Rules

| Sector | Systems | Deadline | CBOM required |
|--------|---------|----------|---------------|
| Government/Defence | All classified | 2029 | Yes |
| Banking/NBFC | Core banking, payments | 2030 | Yes |
| Insurance | Customer data systems | 2030 | Yes |
| Telecom | Subscriber data, signalling | 2030 | Yes |
| Healthcare | Patient records | 2030 | Yes |
| Other regulated | Per RBI/SEBI/IRDAI guidance | Varies | Yes |

### Citation

> "India's National Quantum Mission allocates ₹6,003 crore for quantum computing, communication, and cryptography, with a focus on building domestic capabilities and ensuring national security in the quantum era." — DST NQM Overview

---

## Policy YAML schema

Each rule in a policy pack follows this schema:

```yaml
rules:
  - id: nist-rsa-signature
    matches:
      asset_type: algorithm
      primitive: signature
      algorithm:
        - RSA
        - RSA-PSS
        - RSASSA-PKCS1-v1_5
    severity: High
    deadline: 2035-12-31
    allowed_replacements:
      - ML-DSA-65
      - ML-DSA-87
      - SLH-DSA-SHA2-128s
    hybrid_allowed: true
    citation: "NIST IR 8547, Section 4.2"
```

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique rule identifier |
| `matches` | object | Asset predicates to match |
| `severity` | enum | Critical, High, Medium, Low |
| `deadline` | date | Compliance deadline (ISO 8601) |
| `allowed_replacements` | list | Acceptable PQC algorithms |
| `hybrid_allowed` | boolean | Whether hybrid schemes satisfy the rule |
| `citation` | string | Source document reference |

---

*Last updated: 2026-12-08*
