import Link from 'next/link';
import { KpiCard } from '@/components/ui/KpiCard';
import { SeverityChip } from '@/components/ui/SeverityChip';
import { DEMO_SUMMARY, DEMO_FINDINGS, DEMO_SCANS, COMPLIANCE_PROFILES } from '@/lib/demo-data';

export default function OverviewPage() {
  return (
    <div className="space-y-6">
      {/* Page header */}
      <div>
        <h1 className="text-xl font-semibold text-[var(--color-text-primary)]">Overview</h1>
        <p className="text-sm text-[var(--color-text-tertiary)]">
          PQC readiness across your organization
        </p>
      </div>

      {/* KPI Grid */}
      <div className="grid grid-cols-4 gap-4">
        <KpiCard
          label="Quantum Readiness"
          value={`${DEMO_SUMMARY.readiness_percent}%`}
          trend={{ direction: 'up', value: DEMO_SUMMARY.trend }}
          variant="safe"
        />
        <KpiCard
          label="Open Findings"
          value={DEMO_SUMMARY.total_findings}
          subtext={`${DEMO_SUMMARY.by_severity.High} high priority`}
        />
        <KpiCard
          label="Repos Scanned"
          value={Object.keys(DEMO_SUMMARY.by_repo).length}
          subtext="Last scan 2h ago"
        />
        <KpiCard
          label="NIST Deadline"
          value="2030"
          subtext="Deprecated after"
          variant="warning"
        />
      </div>

      {/* Main content grid */}
      <div className="grid grid-cols-3 gap-6">
        {/* Findings by Severity */}
        <div className="col-span-2 bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg">
          <div className="px-4 py-3 border-b border-[var(--color-border)] flex items-center justify-between">
            <h2 className="font-medium text-[var(--color-text-primary)]">Findings by Severity</h2>
            <Link href="/risk-queue" className="text-sm text-[var(--color-safe)] hover:underline">
              View all →
            </Link>
          </div>
          <div className="p-4">
            <div className="flex items-end gap-4 h-32">
              {Object.entries(DEMO_SUMMARY.by_severity).map(([severity, count]) => {
                const maxCount = Math.max(...Object.values(DEMO_SUMMARY.by_severity));
                const height = maxCount > 0 ? (count / maxCount) * 100 : 0;
                const colors: Record<string, string> = {
                  Critical: 'bg-[var(--color-critical)]',
                  High: 'bg-[var(--color-high)]',
                  Medium: 'bg-[var(--color-medium)]',
                  Low: 'bg-[var(--color-low)]',
                };
                return (
                  <div key={severity} className="flex-1 flex flex-col items-center gap-2">
                    <div className="w-full flex flex-col items-center justify-end h-24">
                      <span className="text-sm font-medium text-[var(--color-text-primary)] mb-1">{count}</span>
                      <div
                        className={`w-full max-w-[40px] rounded-t ${colors[severity]}`}
                        style={{ height: `${Math.max(height, 4)}%` }}
                      />
                    </div>
                    <span className="text-xs text-[var(--color-text-tertiary)]">{severity}</span>
                  </div>
                );
              })}
            </div>
          </div>
        </div>

        {/* Compliance Profiles */}
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg">
          <div className="px-4 py-3 border-b border-[var(--color-border)] flex items-center justify-between">
            <h2 className="font-medium text-[var(--color-text-primary)]">Compliance</h2>
            <Link href="/compliance" className="text-sm text-[var(--color-safe)] hover:underline">
              Details →
            </Link>
          </div>
          <div className="divide-y divide-[var(--color-border)]">
            {COMPLIANCE_PROFILES.map((profile) => (
              <div key={profile.id} className="px-4 py-3 flex items-center justify-between">
                <div>
                  <div className="text-sm font-medium text-[var(--color-text-primary)]">{profile.name}</div>
                  <div className="text-xs text-[var(--color-text-tertiary)]">Deadline: {profile.deadline}</div>
                </div>
                <div className="text-right">
                  <div className="text-lg font-semibold text-[var(--color-safe)]">{profile.readiness}%</div>
                  <div className="text-xs text-[var(--color-text-tertiary)]">{profile.findings} findings</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Bottom row */}
      <div className="grid grid-cols-2 gap-6">
        {/* Top Findings */}
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg">
          <div className="px-4 py-3 border-b border-[var(--color-border)] flex items-center justify-between">
            <h2 className="font-medium text-[var(--color-text-primary)]">Top Risk Findings</h2>
            <Link href="/risk-queue" className="text-sm text-[var(--color-safe)] hover:underline">
              View queue →
            </Link>
          </div>
          <div className="divide-y divide-[var(--color-border)]">
            {DEMO_FINDINGS.slice(0, 4).map((finding) => (
              <Link
                key={finding.id}
                href={`/risk-queue?id=${finding.id}`}
                className="px-4 py-3 flex items-center justify-between hover:bg-[var(--color-bg-tertiary)] transition-colors"
              >
                <div className="flex items-center gap-3">
                  <SeverityChip severity={finding.severity} />
                  <div>
                    <div className="text-sm text-[var(--color-text-primary)]">{finding.algorithm}</div>
                    <div className="text-xs text-[var(--color-text-tertiary)] font-mono">{finding.repo}</div>
                  </div>
                </div>
                <div className="text-right">
                  <span className="text-lg font-semibold text-[var(--color-text-primary)]">{finding.risk_score}</span>
                  <span className="text-xs text-[var(--color-text-tertiary)]">/100</span>
                </div>
              </Link>
            ))}
          </div>
        </div>

        {/* Recent Scans */}
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg">
          <div className="px-4 py-3 border-b border-[var(--color-border)] flex items-center justify-between">
            <h2 className="font-medium text-[var(--color-text-primary)]">Recent Scans</h2>
            <Link href="/scans" className="text-sm text-[var(--color-safe)] hover:underline">
              History →
            </Link>
          </div>
          <div className="divide-y divide-[var(--color-border)]">
            {DEMO_SCANS.map((scan) => (
              <div key={scan.id} className="px-4 py-3 flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <div className="w-2 h-2 rounded-full bg-[var(--color-safe)]" />
                  <div>
                    <div className="text-sm text-[var(--color-text-primary)] font-mono">{scan.repo}</div>
                    <div className="text-xs text-[var(--color-text-tertiary)]">{scan.at}</div>
                  </div>
                </div>
                <div className="text-sm text-[var(--color-text-secondary)]">
                  {scan.findings} {scan.findings === 1 ? 'finding' : 'findings'}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
