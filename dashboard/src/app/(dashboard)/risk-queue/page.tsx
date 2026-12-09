'use client';

import { useState } from 'react';
import { SeverityChip } from '@/components/ui/SeverityChip';
import { StatusChip } from '@/components/ui/StatusChip';
import { DEMO_FINDINGS } from '@/lib/demo-data';

type Finding = typeof DEMO_FINDINGS[0];

function FindingDetail({ finding, onClose }: { finding: Finding; onClose: () => void }) {
  return (
    <div className="w-[480px] h-full bg-[var(--color-bg-secondary)] border-l border-[var(--color-border)] flex flex-col">
      {/* Header */}
      <div className="px-4 py-3 border-b border-[var(--color-border)] flex items-center justify-between">
        <div className="flex items-center gap-2">
          <SeverityChip severity={finding.severity} />
          <span className="text-sm font-medium text-[var(--color-text-primary)]">{finding.algorithm}</span>
        </div>
        <button
          onClick={onClose}
          className="p-1 text-[var(--color-text-tertiary)] hover:text-[var(--color-text-primary)] transition-colors"
        >
          <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>

      {/* Content */}
      <div className="flex-1 overflow-auto p-4 space-y-6">
        {/* Risk Score */}
        <div className="flex items-center justify-between p-4 bg-[var(--color-bg-tertiary)] rounded-lg">
          <div>
            <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider">Risk Score</div>
            <div className="text-3xl font-bold text-[var(--color-text-primary)]">{finding.risk_score}</div>
          </div>
          <div className="w-16 h-16 relative">
            <svg className="w-16 h-16 -rotate-90" viewBox="0 0 36 36">
              <circle cx="18" cy="18" r="15" fill="none" stroke="var(--color-bg-primary)" strokeWidth="3"/>
              <circle
                cx="18" cy="18" r="15" fill="none"
                stroke={finding.risk_score >= 70 ? 'var(--color-high)' : finding.risk_score >= 40 ? 'var(--color-medium)' : 'var(--color-low)'}
                strokeWidth="3"
                strokeDasharray={`${finding.risk_score}, 100`}
                strokeLinecap="round"
              />
            </svg>
          </div>
        </div>

        {/* Risk Factors */}
        <div>
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-2">Risk Factors</div>
          <div className="space-y-1">
            {finding.factors.map((factor, i) => (
              <div key={i} className="text-sm text-[var(--color-text-secondary)] font-mono bg-[var(--color-bg-tertiary)] px-2 py-1 rounded">
                {factor}
              </div>
            ))}
          </div>
        </div>

        {/* Location */}
        <div>
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-2">Location</div>
          <div className="font-mono text-sm text-[var(--color-safe)]">
            {finding.file}:{finding.line}
          </div>
          <div className="text-xs text-[var(--color-text-tertiary)] mt-1">in {finding.repo}</div>
        </div>

        {/* Code */}
        <div>
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-2">Code</div>
          <pre className="bg-[var(--color-bg-primary)] border border-[var(--color-border)] rounded-lg p-3 text-xs font-mono text-[var(--color-text-secondary)] overflow-x-auto">
            <code>{finding.snippet}</code>
          </pre>
        </div>

        {/* Issue */}
        <div>
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-2">Issue</div>
          <p className="text-sm text-[var(--color-text-primary)]">{finding.message}</p>
        </div>

        {/* Remediation */}
        <div>
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-2">Remediation</div>
          <p className="text-sm text-[var(--color-text-secondary)]">
            Replace <span className="font-mono text-[var(--color-critical)]">{finding.algorithm}</span> with post-quantum safe alternative:
            {finding.usage === 'key_establishment' && (
              <span className="font-mono text-[var(--color-safe)]"> ML-KEM-768</span>
            )}
            {finding.usage === 'signature' && (
              <span className="font-mono text-[var(--color-safe)]"> ML-DSA-65</span>
            )}
            {finding.usage === 'encryption' && (
              <span className="font-mono text-[var(--color-safe)]"> ML-KEM-768</span>
            )}
            {finding.usage === 'hash' && (
              <span className="font-mono text-[var(--color-safe)]"> SHA-3-256</span>
            )}
          </p>
        </div>
      </div>

      {/* Actions */}
      <div className="px-4 py-3 border-t border-[var(--color-border)] flex gap-3">
        <button className="flex-1 py-2 px-4 bg-[var(--color-safe)] text-white text-sm font-medium rounded-lg hover:opacity-90 transition-opacity">
          Generate Fix PR
        </button>
        <button className="py-2 px-4 border border-[var(--color-border)] text-[var(--color-text-secondary)] text-sm font-medium rounded-lg hover:bg-[var(--color-bg-tertiary)] transition-colors">
          Accept Risk
        </button>
      </div>
    </div>
  );
}

export default function RiskQueuePage() {
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [severityFilter, setSeverityFilter] = useState<string>('all');
  const [repoFilter, setRepoFilter] = useState<string>('all');

  const selectedFinding = DEMO_FINDINGS.find(f => f.id === selectedId);

  const filteredFindings = DEMO_FINDINGS.filter(f => {
    if (severityFilter !== 'all' && f.severity !== severityFilter) return false;
    if (repoFilter !== 'all' && f.repo !== repoFilter) return false;
    return true;
  });

  const repos = Array.from(new Set(DEMO_FINDINGS.map(f => f.repo)));

  return (
    <div className="flex h-[calc(100vh-8rem)]">
      {/* Main content */}
      <div className="flex-1 flex flex-col min-w-0">
        {/* Header */}
        <div className="mb-4 flex items-center justify-between">
          <div>
            <h1 className="text-xl font-semibold text-[var(--color-text-primary)]">Risk Queue</h1>
            <p className="text-sm text-[var(--color-text-tertiary)]">
              {filteredFindings.length} findings sorted by risk score
            </p>
          </div>

          {/* Filters */}
          <div className="flex gap-3">
            <select
              value={severityFilter}
              onChange={(e) => setSeverityFilter(e.target.value)}
              className="px-3 py-1.5 text-sm bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg text-[var(--color-text-secondary)]"
            >
              <option value="all">All severities</option>
              <option value="Critical">Critical</option>
              <option value="High">High</option>
              <option value="Medium">Medium</option>
              <option value="Low">Low</option>
            </select>
            <select
              value={repoFilter}
              onChange={(e) => setRepoFilter(e.target.value)}
              className="px-3 py-1.5 text-sm bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg text-[var(--color-text-secondary)]"
            >
              <option value="all">All repos</option>
              {repos.map(repo => (
                <option key={repo} value={repo}>{repo}</option>
              ))}
            </select>
          </div>
        </div>

        {/* Table */}
        <div className="flex-1 bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg overflow-hidden">
          <table className="w-full">
            <thead className="bg-[var(--color-bg-tertiary)] text-left text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider sticky top-0">
              <tr>
                <th className="py-3 px-4">Severity</th>
                <th className="py-3 px-4">Algorithm</th>
                <th className="py-3 px-4">Location</th>
                <th className="py-3 px-4">Status</th>
                <th className="py-3 px-4 text-right">Score</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[var(--color-border)]">
              {filteredFindings.map(finding => (
                <tr
                  key={finding.id}
                  onClick={() => setSelectedId(finding.id)}
                  className={`cursor-pointer transition-colors ${
                    selectedId === finding.id
                      ? 'bg-[var(--color-safe)]/5'
                      : 'hover:bg-[var(--color-bg-tertiary)]'
                  }`}
                >
                  <td className="py-3 px-4">
                    <SeverityChip severity={finding.severity} />
                  </td>
                  <td className="py-3 px-4">
                    <div className="text-sm text-[var(--color-text-primary)]">{finding.algorithm}</div>
                    <div className="text-xs text-[var(--color-text-tertiary)]">{finding.usage}</div>
                  </td>
                  <td className="py-3 px-4">
                    <div className="text-sm text-[var(--color-text-primary)] font-mono truncate max-w-[200px]">
                      {finding.file}
                    </div>
                    <div className="text-xs text-[var(--color-text-tertiary)]">
                      {finding.repo} · Line {finding.line}
                    </div>
                  </td>
                  <td className="py-3 px-4">
                    <StatusChip status={finding.status} />
                  </td>
                  <td className="py-3 px-4 text-right">
                    <span className="text-lg font-semibold text-[var(--color-text-primary)]">{finding.risk_score}</span>
                    <span className="text-sm text-[var(--color-text-tertiary)]">/100</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Detail panel */}
      {selectedFinding && (
        <FindingDetail
          finding={selectedFinding}
          onClose={() => setSelectedId(null)}
        />
      )}
    </div>
  );
}
