'use client';

import { useState } from 'react';
import { SeverityChip } from '@/components/ui/SeverityChip';
import { COMPLIANCE_PROFILES, DEMO_FINDINGS } from '@/lib/demo-data';

const profileDetails: Record<string, {
  deadlines: string[];
  algorithms: string[];
  requirements: { id: string; name: string; status: 'pass' | 'fail' | 'partial'; findings: number }[];
}> = {
  nist: {
    deadlines: ['Deprecated: 2030', 'Disallowed: 2035'],
    algorithms: ['ML-KEM-768/1024', 'ML-DSA-65/87', 'SLH-DSA'],
    requirements: [
      { id: 'nist-1', name: 'No RSA < 3072 for key establishment', status: 'fail', findings: 2 },
      { id: 'nist-2', name: 'No ECDH/ECDSA for new systems', status: 'fail', findings: 3 },
      { id: 'nist-3', name: 'SHA-256 acceptable until 2030', status: 'pass', findings: 0 },
      { id: 'nist-4', name: 'PQC hybrid mode available', status: 'partial', findings: 0 },
    ],
  },
  cnsa: {
    deadlines: ['Software/firmware: 1 Jan 2027', 'Web browsers: 2025'],
    algorithms: ['ML-KEM-1024', 'ML-DSA-87', 'LMS/XMSS'],
    requirements: [
      { id: 'cnsa-1', name: 'ML-KEM-1024 for key establishment', status: 'fail', findings: 3 },
      { id: 'cnsa-2', name: 'ML-DSA-87 for signatures', status: 'fail', findings: 2 },
      { id: 'cnsa-3', name: 'No classical-only algorithms', status: 'fail', findings: 6 },
    ],
  },
  india: {
    deadlines: ['Enterprise foundations: 2028', 'High-priority: 2030', 'Complete: 2033'],
    algorithms: ['ML-KEM', 'ML-DSA', 'CBOM required'],
    requirements: [
      { id: 'india-1', name: 'CBOM inventory complete', status: 'pass', findings: 0 },
      { id: 'india-2', name: 'High-risk systems identified', status: 'pass', findings: 0 },
      { id: 'india-3', name: 'Migration plan documented', status: 'partial', findings: 2 },
      { id: 'india-4', name: 'PQC migration initiated', status: 'fail', findings: 3 },
    ],
  },
};

export default function CompliancePage() {
  const [selectedProfile, setSelectedProfile] = useState('nist');
  const profile = COMPLIANCE_PROFILES.find(p => p.id === selectedProfile)!;
  const details = profileDetails[selectedProfile];

  const passCount = details.requirements.filter(r => r.status === 'pass').length;
  const totalCount = details.requirements.length;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-xl font-semibold text-[var(--color-text-primary)]">Compliance</h1>
          <p className="text-sm text-[var(--color-text-tertiary)]">
            Track readiness against PQC compliance standards
          </p>
        </div>
        <div className="flex gap-2">
          <button className="px-4 py-2 text-sm bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg text-[var(--color-text-secondary)] hover:bg-[var(--color-bg-tertiary)] transition-colors">
            Export PDF
          </button>
          <button className="px-4 py-2 text-sm bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg text-[var(--color-text-secondary)] hover:bg-[var(--color-bg-tertiary)] transition-colors">
            Export CBOM
          </button>
        </div>
      </div>

      {/* Profile cards */}
      <div className="grid grid-cols-3 gap-4">
        {COMPLIANCE_PROFILES.map(p => (
          <button
            key={p.id}
            onClick={() => setSelectedProfile(p.id)}
            className={`p-4 rounded-lg border text-left transition-all ${
              selectedProfile === p.id
                ? 'bg-[var(--color-safe)]/10 border-[var(--color-safe)]'
                : 'bg-[var(--color-bg-secondary)] border-[var(--color-border)] hover:border-[var(--color-text-tertiary)]'
            }`}
          >
            <div className="flex items-center justify-between mb-2">
              <span className="font-medium text-[var(--color-text-primary)]">{p.name}</span>
              {selectedProfile === p.id && (
                <svg className="w-5 h-5 text-[var(--color-safe)]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
              )}
            </div>
            <div className="text-2xl font-bold text-[var(--color-safe)] mb-1">{p.readiness}%</div>
            <div className="text-xs text-[var(--color-text-tertiary)]">
              Deadline: {p.deadline} · {p.findings} findings
            </div>
          </button>
        ))}
      </div>

      {/* Profile details */}
      <div className="grid grid-cols-3 gap-6">
        {/* Requirements */}
        <div className="col-span-2 bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg">
          <div className="px-4 py-3 border-b border-[var(--color-border)] flex items-center justify-between">
            <h2 className="font-medium text-[var(--color-text-primary)]">Requirements</h2>
            <span className="text-sm text-[var(--color-text-tertiary)]">
              {passCount} of {totalCount} passing
            </span>
          </div>
          <div className="divide-y divide-[var(--color-border)]">
            {details.requirements.map(req => (
              <div key={req.id} className="px-4 py-3 flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <div className={`w-2 h-2 rounded-full ${
                    req.status === 'pass' ? 'bg-[var(--color-safe)]' :
                    req.status === 'fail' ? 'bg-[var(--color-critical)]' :
                    'bg-[var(--color-warning)]'
                  }`} />
                  <span className="text-sm text-[var(--color-text-primary)]">{req.name}</span>
                </div>
                <div className="flex items-center gap-4">
                  {req.findings > 0 && (
                    <span className="text-xs text-[var(--color-text-tertiary)]">
                      {req.findings} findings
                    </span>
                  )}
                  <span className={`text-xs font-medium px-2 py-0.5 rounded ${
                    req.status === 'pass' ? 'bg-[var(--color-safe)]/10 text-[var(--color-safe)]' :
                    req.status === 'fail' ? 'bg-[var(--color-critical)]/10 text-[var(--color-critical)]' :
                    'bg-[var(--color-warning)]/10 text-[var(--color-warning)]'
                  }`}>
                    {req.status === 'pass' ? 'Pass' : req.status === 'fail' ? 'Fail' : 'Partial'}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Profile info */}
        <div className="space-y-4">
          <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
            <h3 className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-3">Deadlines</h3>
            <div className="space-y-2">
              {details.deadlines.map((d, i) => (
                <div key={i} className="text-sm text-[var(--color-text-primary)]">{d}</div>
              ))}
            </div>
          </div>

          <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
            <h3 className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-3">Required Algorithms</h3>
            <div className="flex flex-wrap gap-2">
              {details.algorithms.map((a, i) => (
                <span key={i} className="px-2 py-1 text-xs font-mono bg-[var(--color-safe)]/10 text-[var(--color-safe)] rounded">
                  {a}
                </span>
              ))}
            </div>
          </div>

          {/* Readiness gauge */}
          <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
            <h3 className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-3">Readiness</h3>
            <div className="flex items-center justify-center">
              <div className="relative w-24 h-24">
                <svg className="w-24 h-24 -rotate-90" viewBox="0 0 36 36">
                  <circle cx="18" cy="18" r="15" fill="none" stroke="var(--color-bg-tertiary)" strokeWidth="3"/>
                  <circle
                    cx="18" cy="18" r="15" fill="none"
                    stroke="var(--color-safe)"
                    strokeWidth="3"
                    strokeDasharray={`${profile.readiness}, 100`}
                    strokeLinecap="round"
                  />
                </svg>
                <span className="absolute inset-0 flex items-center justify-center text-xl font-bold text-[var(--color-safe)]">
                  {profile.readiness}%
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
