# CipherQC Opengrep Detection Rules

Detection rules for finding quantum-vulnerable cryptography using [Opengrep](https://github.com/opengrep/opengrep) (LGPL-2.1).

## Structure

```
rules/opengrep/
  python.yaml      # Python crypto detection
  javascript.yaml  # JavaScript/TypeScript crypto detection
  java.yaml        # Java JCA/BouncyCastle (future)
  go.yaml          # Go crypto/* (future)
  csharp.yaml      # C# System.Security (future)
```

## Running rules

```bash
# Scan with opengrep
opengrep scan --config rules/opengrep/python.yaml path/to/code

# Or via CipherQC CLI
cipherqc scan path/to/code --profile nist-ir-8547
```

## Rule format

Each rule follows the opengrep YAML schema:

```yaml
rules:
  - id: rule-id
    message: "Human-readable description"
    severity: WARNING | ERROR | INFO
    languages: [python]
    pattern: |
      pattern-to-match(...)
    metadata:
      category: quantum-vulnerable | classically-weak
      algorithm: RSA | ECDSA | ECDH | MD5 | SHA1 | ...
      usage: key_establishment | signature | encryption | hash
      references:
        - https://csrc.nist.gov/pubs/ir/8547/ipd
```

## Metadata fields

| Field | Values | Purpose |
|-------|--------|---------|
| `category` | `quantum-vulnerable`, `classically-weak` | Classification |
| `algorithm` | `RSA`, `ECDSA`, `ECDH`, `EdDSA`, `MD5`, `SHA1`, etc. | Specific algorithm |
| `usage` | `key_establishment`, `signature`, `encryption`, `hash` | Cryptographic operation |
| `cwe` | CWE ID | Common Weakness Enumeration |
| `references` | URLs | Standard citations |

## Writing rules

1. Each rule should detect ONE specific pattern
2. Include true negatives in fixtures (e.g., HMAC-SHA1 is safe)
3. Use pattern-not to exclude false positives
4. Test against `benchmarks/fixtures/` before committing

## Licence note

These rules are original work by CipherQC, not derived from Semgrep-maintained rules (which have a different licence). We write our own rules to ensure Apache-2.0 compatibility.
