# CipherQC Benchmark

Labelled corpus for measuring detection precision and recall.

## Structure

```
benchmarks/
  fixtures/
    java-jca-rsa/
      src/Example.java
      expected.json
    python-ecdh/
      src/example.py
      expected.json
    ...
  scorer.py
```

## Expected format

Each `expected.json`:

```json
{
  "findings": [
    {
      "file": "src/Example.java",
      "line": 47,
      "algorithm": "RSA",
      "usage": "key_establishment",
      "layer": "code"
    }
  ],
  "true_negatives": [
    {
      "file": "src/Safe.java",
      "line": 10,
      "reason": "ML-KEM is PQC"
    }
  ]
}
```

## Running

```bash
cipherqc bench
# or
uv run cipherqc bench --path benchmarks
```

## Metrics

- **Precision**: TP / (TP + FP) — how many findings are real
- **Recall**: TP / (TP + FN) — how many real issues were found
- **Layer breakdown**: metrics per layer (code, config, cert, deps)

CI fails if precision or recall drops more than 2 points from baseline.
