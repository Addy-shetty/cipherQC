# CipherQC — Runbook

Operations procedures for deployment, maintenance, and incident response.

---

## Deployment

### Prerequisites

- Docker and Docker Compose
- PostgreSQL 16
- Redis 7+
- Domain with TLS certificate
- GitHub App configured

### Environment variables

```bash
# Database
DATABASE_URL=postgresql://user:pass@host:5432/cipherqc
REDIS_URL=redis://host:6379/0

# GitHub App
GITHUB_APP_ID=123456
GITHUB_APP_PRIVATE_KEY_PATH=/secrets/github-app.pem
GITHUB_WEBHOOK_SECRET=your-webhook-secret
GITHUB_CLIENT_ID=Iv1.xxx
GITHUB_CLIENT_SECRET=xxx

# LLM (Tier 2 fixes)
ANTHROPIC_API_KEY=sk-ant-xxx

# Data retention (on-prem)
DATA_RETENTION_MONTHS=6  # 3-9 per contract

# Optional
SENTRY_DSN=https://xxx@sentry.io/xxx
LOG_LEVEL=INFO
```

### Deploy steps

1. **Provision infrastructure**
   ```bash
   # Create database
   createdb cipherqc
   
   # Run migrations
   uv run alembic upgrade head
   ```

2. **Configure GitHub App**
   - Create app at github.com/settings/apps
   - Set webhook URL to `https://your-domain/api/webhooks/github`
   - Set permissions per ARCHITECTURE.md
   - Download private key, store securely

3. **Start services**
   ```bash
   docker compose up -d
   ```

4. **Verify**
   ```bash
   curl https://your-domain/api/health
   # Should return {"status": "healthy"}
   ```

### Helm chart (on-prem)

```bash
helm repo add cipherqc https://charts.cipherqc.dev
helm install cipherqc cipherqc/cipherqc \
  --set postgresql.enabled=true \
  --set redis.enabled=true \
  --set github.appId=123456 \
  --set-file github.privateKey=/path/to/key.pem
```

---

## GitHub App key rotation

**When:** Quarterly, or if key may be compromised.

1. Generate new key in GitHub App settings
2. Store new key in secret manager
3. Update `GITHUB_APP_PRIVATE_KEY_PATH` or secret reference
4. Restart API and worker services
5. Verify webhook processing with test repo
6. Delete old key from GitHub App settings
7. Delete old key from secret manager

```bash
# Verify after rotation
curl -X POST https://your-domain/api/webhooks/github/ping \
  -H "X-GitHub-Event: ping" \
  -H "X-Hub-Signature-256: sha256=..." \
  -d '{"zen": "test"}'
```

---

## Database backup and restore

### Backup

```bash
# Daily automated backup
pg_dump -Fc cipherqc > /backups/cipherqc-$(date +%Y%m%d).dump

# Verify backup
pg_restore --list /backups/cipherqc-20261208.dump
```

### Restore

```bash
# Stop services
docker compose stop api worker

# Restore to new database
createdb cipherqc_restore
pg_restore -d cipherqc_restore /backups/cipherqc-20261208.dump

# Verify data
psql cipherqc_restore -c "SELECT count(*) FROM organisations;"

# Swap databases
psql -c "ALTER DATABASE cipherqc RENAME TO cipherqc_old;"
psql -c "ALTER DATABASE cipherqc_restore RENAME TO cipherqc;"

# Start services
docker compose start api worker

# Verify
curl https://your-domain/api/health
```

---

## Incident response

### Severity levels

| Level | Description | Response time |
|-------|-------------|---------------|
| P1 | Service down, data breach | 15 minutes |
| P2 | Major feature broken | 1 hour |
| P3 | Minor issue, workaround exists | 4 hours |
| P4 | Cosmetic, low impact | Next business day |

### P1: Service outage

1. **Acknowledge** — Post in incident channel
2. **Assess** — Check health endpoints, logs, metrics
3. **Mitigate** — Restart services, scale up, failover
4. **Communicate** — Update status page
5. **Resolve** — Root cause fix
6. **Review** — Blameless postmortem within 48h

### P1: Potential data breach

1. **Isolate** — Revoke compromised credentials immediately
2. **Assess** — Determine scope (which orgs, which data)
3. **Contain** — Block attacker access, preserve logs
4. **Notify** — Legal, affected customers per SLA
5. **Remediate** — Patch vulnerability, rotate all secrets
6. **Review** — Full security review, timeline, disclosure

### Common issues

| Symptom | Check | Fix |
|---------|-------|-----|
| Webhooks not processing | Redis connection, worker logs | Restart worker, check Redis |
| Scans timing out | Scanner container resources | Increase limits, check cbomkit/opengrep |
| Dashboard 500 errors | API logs, database connection | Check pg_stat_activity, restart API |
| Auth failures | GitHub OAuth config, session store | Verify client ID/secret, check Redis |

---

## Monitoring

### Health checks

| Endpoint | Expected | Check interval |
|----------|----------|----------------|
| `/api/health` | `{"status": "healthy"}` | 30s |
| `/api/health/db` | `{"status": "healthy"}` | 60s |
| `/api/health/redis` | `{"status": "healthy"}` | 60s |

### Key metrics

| Metric | Alert threshold |
|--------|-----------------|
| API latency p99 | > 2s |
| Worker queue depth | > 100 |
| Scan duration p95 | > 10m |
| Error rate | > 1% |
| Database connections | > 80% pool |

### Log locations

| Service | Location |
|---------|----------|
| API | stdout / `/var/log/cipherqc/api.log` |
| Worker | stdout / `/var/log/cipherqc/worker.log` |
| Scanner containers | Docker logs |
| PostgreSQL | `/var/log/postgresql/` |

---

## Maintenance windows

**When:** Monthly, second Tuesday, 02:00–04:00 UTC

**Procedure:**
1. Post maintenance notice 48h ahead
2. Enable maintenance mode (503 on API)
3. Run database maintenance (VACUUM, REINDEX)
4. Apply security patches
5. Run migrations if needed
6. Restart services
7. Verify health checks
8. Disable maintenance mode
9. Post completion notice

---

## Contacts

| Role | Contact |
|------|---------|
| On-call primary | PagerDuty rotation |
| On-call secondary | PagerDuty rotation |
| Security | security@cipherqc.dev |
| Database admin | TBD |
| GitHub support | support.github.com |

---

*Last updated: 2026-12-08*
