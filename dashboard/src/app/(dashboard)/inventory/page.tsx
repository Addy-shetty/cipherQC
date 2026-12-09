'use client';

import { useState } from 'react';
import { StatusChip } from '@/components/ui/StatusChip';

const CBOM_INVENTORY = [
  { id: '1', type: 'algorithm', name: 'RSA-2048', usage: 'key_establishment', status: 'needs-plan' as const, locations: 3, repos: ['auth-service', 'user-api'] },
  { id: '2', type: 'algorithm', name: 'ECDH-P256', usage: 'key_establishment', status: 'needs-plan' as const, locations: 2, repos: ['payments-api', 'authlib'] },
  { id: '3', type: 'algorithm', name: 'ECDSA-P256', usage: 'signature', status: 'needs-plan' as const, locations: 4, repos: ['authlib'] },
  { id: '4', type: 'algorithm', name: 'AES-256-GCM', usage: 'encryption', status: 'quantum-safe' as const, locations: 8, repos: ['payments-api', 'auth-service', 'user-api'] },
  { id: '5', type: 'algorithm', name: 'SHA-256', usage: 'hash', status: 'quantum-safe' as const, locations: 12, repos: ['all'] },
  { id: '6', type: 'algorithm', name: 'HMAC-SHA256', usage: 'mac', status: 'quantum-safe' as const, locations: 6, repos: ['auth-service', 'payments-api'] },
  { id: '7', type: 'certificate', name: 'api.acme.com', usage: 'tls', status: 'needs-plan' as const, locations: 1, repos: ['infra'], expiry: '2025-06-15' },
  { id: '8', type: 'certificate', name: 'internal.acme.com', usage: 'tls', status: 'needs-plan' as const, locations: 1, repos: ['infra'], expiry: '2025-09-20' },
  { id: '9', type: 'protocol', name: 'TLS 1.3', usage: 'transport', status: 'quantum-safe' as const, locations: 4, repos: ['nginx-config'] },
  { id: '10', type: 'library', name: 'pyca/cryptography 44.0.0', usage: 'crypto-lib', status: 'quantum-safe' as const, locations: 1, repos: ['requirements.txt'] },
];

export default function InventoryPage() {
  const [typeFilter, setTypeFilter] = useState<string>('all');
  const [statusFilter, setStatusFilter] = useState<string>('all');

  const filtered = CBOM_INVENTORY.filter(item => {
    if (typeFilter !== 'all' && item.type !== typeFilter) return false;
    if (statusFilter !== 'all' && item.status !== statusFilter) return false;
    return true;
  });

  const safeCount = CBOM_INVENTORY.filter(i => i.status === 'quantum-safe').length;
  const needsPlanCount = CBOM_INVENTORY.filter(i => i.status === 'needs-plan').length;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-xl font-semibold text-[var(--color-text-primary)]">Crypto Inventory</h1>
          <p className="text-sm text-[var(--color-text-tertiary)]">
            Complete CBOM of cryptographic assets
          </p>
        </div>
        <button className="px-4 py-2 text-sm bg-[var(--color-safe)] text-white rounded-lg hover:opacity-90 transition-opacity">
          Export CBOM
        </button>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-4 gap-4">
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-1">Total Assets</div>
          <div className="text-2xl font-semibold text-[var(--color-text-primary)]">{CBOM_INVENTORY.length}</div>
        </div>
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4 border-l-4 border-l-[var(--color-safe)]">
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-1">Quantum-Safe</div>
          <div className="text-2xl font-semibold text-[var(--color-safe)]">{safeCount}</div>
        </div>
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4 border-l-4 border-l-[var(--color-warning)]">
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-1">Needs Migration</div>
          <div className="text-2xl font-semibold text-[var(--color-warning)]">{needsPlanCount}</div>
        </div>
        <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4">
          <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-1">Certificates</div>
          <div className="text-2xl font-semibold text-[var(--color-text-primary)]">
            {CBOM_INVENTORY.filter(i => i.type === 'certificate').length}
          </div>
        </div>
      </div>

      {/* Filters */}
      <div className="flex gap-3">
        <select
          value={typeFilter}
          onChange={(e) => setTypeFilter(e.target.value)}
          className="px-3 py-1.5 text-sm bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg text-[var(--color-text-secondary)]"
        >
          <option value="all">All types</option>
          <option value="algorithm">Algorithms</option>
          <option value="certificate">Certificates</option>
          <option value="protocol">Protocols</option>
          <option value="library">Libraries</option>
        </select>
        <select
          value={statusFilter}
          onChange={(e) => setStatusFilter(e.target.value)}
          className="px-3 py-1.5 text-sm bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg text-[var(--color-text-secondary)]"
        >
          <option value="all">All statuses</option>
          <option value="quantum-safe">Quantum-safe</option>
          <option value="needs-plan">Needs migration</option>
        </select>
      </div>

      {/* Table */}
      <div className="bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg overflow-hidden">
        <table className="w-full">
          <thead className="bg-[var(--color-bg-tertiary)] text-left text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider">
            <tr>
              <th className="py-3 px-4">Asset</th>
              <th className="py-3 px-4">Type</th>
              <th className="py-3 px-4">Usage</th>
              <th className="py-3 px-4">Status</th>
              <th className="py-3 px-4">Locations</th>
              <th className="py-3 px-4">Repos</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-[var(--color-border)]">
            {filtered.map(item => (
              <tr key={item.id} className="hover:bg-[var(--color-bg-tertiary)] transition-colors">
                <td className="py-3 px-4">
                  <div className="text-sm font-mono text-[var(--color-text-primary)]">{item.name}</div>
                  {item.expiry && (
                    <div className="text-xs text-[var(--color-warning)]">Expires: {item.expiry}</div>
                  )}
                </td>
                <td className="py-3 px-4">
                  <span className="text-xs px-2 py-0.5 rounded bg-[var(--color-bg-tertiary)] text-[var(--color-text-secondary)] capitalize">
                    {item.type}
                  </span>
                </td>
                <td className="py-3 px-4 text-sm text-[var(--color-text-secondary)]">
                  {item.usage}
                </td>
                <td className="py-3 px-4">
                  <StatusChip status={item.status} />
                </td>
                <td className="py-3 px-4 text-sm text-[var(--color-text-secondary)]">
                  {item.locations}
                </td>
                <td className="py-3 px-4">
                  <div className="flex flex-wrap gap-1">
                    {item.repos.slice(0, 2).map(repo => (
                      <span key={repo} className="text-xs px-1.5 py-0.5 rounded bg-[var(--color-bg-primary)] text-[var(--color-text-tertiary)] font-mono">
                        {repo}
                      </span>
                    ))}
                    {item.repos.length > 2 && (
                      <span className="text-xs text-[var(--color-text-tertiary)]">
                        +{item.repos.length - 2}
                      </span>
                    )}
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
