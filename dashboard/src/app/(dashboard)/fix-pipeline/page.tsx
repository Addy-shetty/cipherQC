'use client';

import { DEMO_FIX_PIPELINE, DEMO_FINDINGS } from '@/lib/demo-data';

const statusSteps = [
  { id: 'drafted', label: 'Drafted' },
  { id: 'tests-passing', label: 'Tests Passing' },
  { id: 'in-review', label: 'In Review' },
  { id: 'merged', label: 'Merged' },
];

function ProgressStepper({ currentStatus }: { currentStatus: string }) {
  const currentIndex = statusSteps.findIndex(s => s.id === currentStatus);

  return (
    <div className="flex items-center gap-1">
      {statusSteps.map((step, i) => {
        const isComplete = i < currentIndex;
        const isCurrent = i === currentIndex;
        return (
          <div key={step.id} className="flex items-center">
            <div className={`w-6 h-6 rounded-full flex items-center justify-center text-xs font-medium ${
              isComplete ? 'bg-[var(--color-safe)] text-white' :
              isCurrent ? 'bg-[var(--color-accent)] text-white' :
              'bg-[var(--color-bg-tertiary)] text-[var(--color-text-tertiary)]'
            }`}>
              {isComplete ? (
                <svg className="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
                </svg>
              ) : (
                i + 1
              )}
            </div>
            {i < statusSteps.length - 1 && (
              <div className={`w-8 h-0.5 ${
                isComplete ? 'bg-[var(--color-safe)]' : 'bg-[var(--color-bg-tertiary)]'
              }`} />
            )}
          </div>
        );
      })}
    </div>
  );
}

export default function FixPipelinePage() {
  const pendingFindings = DEMO_FINDINGS.filter(f => f.status === 'open' && f.severity !== 'Low');

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-xl font-semibold text-[var(--color-text-primary)]">Fix Pipeline</h1>
        <p className="text-sm text-[var(--color-text-tertiary)]">
          Track automated fixes from draft to merge
        </p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-4 gap-4">
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-1">In Progress</div>
          <div className="text-2xl font-semibold text-[var(--color-text-primary)]">{DEMO_FIX_PIPELINE.length}</div>
        </div>
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-1">Pending Review</div>
          <div className="text-2xl font-semibold text-[var(--color-text-primary)]">
            {DEMO_FIX_PIPELINE.filter(p => p.status === 'in-review').length}
          </div>
        </div>
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-1">Merged This Week</div>
          <div className="text-2xl font-semibold text-[var(--color-safe)]">0</div>
        </div>
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-1">Ready to Fix</div>
          <div className="text-2xl font-semibold text-[var(--color-text-primary)]">{pendingFindings.length}</div>
        </div>
      </div>

      {/* Active PRs */}
      <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg">
        <div className="px-4 py-3 border-b border-[var(--color-border)]">
          <h2 className="font-medium text-[var(--color-text-primary)]">Active Fix PRs</h2>
        </div>
        <div className="divide-y divide-[var(--color-border)]">
          {DEMO_FIX_PIPELINE.map(pr => (
            <div key={pr.id} className="px-4 py-4 flex items-center justify-between">
              <div className="flex items-center gap-4">
                <div className="w-8 h-8 rounded bg-[var(--color-accent)]/10 flex items-center justify-center">
                  <svg className="w-4 h-4 text-[var(--color-accent)]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
                  </svg>
                </div>
                <div>
                  <div className="text-sm font-medium text-[var(--color-text-primary)]">{pr.title}</div>
                  <div className="text-xs text-[var(--color-text-tertiary)]">{pr.repo}</div>
                </div>
              </div>

              <div className="flex items-center gap-6">
                {/* Checks */}
                <div className="flex items-center gap-3 text-sm">
                  <span className={`flex items-center gap-1 ${pr.checks.build ? 'text-[var(--color-safe)]' : 'text-[var(--color-text-tertiary)]'}`}>
                    {pr.checks.build ? '✓' : '○'} Build
                  </span>
                  <span className={`flex items-center gap-1 ${pr.checks.tests ? 'text-[var(--color-safe)]' : 'text-[var(--color-text-tertiary)]'}`}>
                    {pr.checks.tests ? '✓' : '○'} Tests
                  </span>
                  <span className={`flex items-center gap-1 ${pr.checks.kat ? 'text-[var(--color-safe)]' : 'text-[var(--color-warning)]'}`}>
                    {pr.checks.kat ? '✓' : '○'} KAT
                  </span>
                </div>

                <ProgressStepper currentStatus={pr.status} />

                <a
                  href="#"
                  className="px-3 py-1.5 text-sm text-[var(--color-safe)] border border-[var(--color-safe)] rounded-lg hover:bg-[var(--color-safe)]/10 transition-colors"
                >
                  View PR →
                </a>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Ready to fix */}
      <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg">
        <div className="px-4 py-3 border-b border-[var(--color-border)] flex items-center justify-between">
          <h2 className="font-medium text-[var(--color-text-primary)]">Ready for Fix Generation</h2>
          <span className="text-xs text-[var(--color-text-tertiary)]">
            Tier 1 & 2 candidates
          </span>
        </div>
        <div className="divide-y divide-[var(--color-border)]">
          {pendingFindings.map(finding => (
            <div key={finding.id} className="px-4 py-3 flex items-center justify-between">
              <div className="flex items-center gap-3">
                <span className={`w-2 h-2 rounded-full ${
                  finding.severity === 'High' ? 'bg-[var(--color-high)]' : 'bg-[var(--color-medium)]'
                }`} />
                <div>
                  <div className="text-sm text-[var(--color-text-primary)]">
                    {finding.algorithm} in {finding.repo}
                  </div>
                  <div className="text-xs text-[var(--color-text-tertiary)] font-mono">
                    {finding.file}:{finding.line}
                  </div>
                </div>
              </div>
              <button className="px-3 py-1.5 text-sm bg-[var(--color-safe)] text-white rounded-lg hover:opacity-90 transition-opacity">
                Generate Fix
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
