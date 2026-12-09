'use client';

import { useState } from 'react';

const profiles = [
  {
    id: 'nist',
    name: 'NIST IR 8547',
    deadlines: ['Deprecated: 2030', 'Disallowed: 2035'],
    algorithms: ['ML-KEM-768/1024', 'ML-DSA-65/87', 'SLH-DSA'],
    link: 'https://csrc.nist.gov/pubs/ir/8547/final',
  },
  {
    id: 'cnsa',
    name: 'CNSA 2.0',
    deadlines: ['NSS acquisition: 1 Jan 2027', 'Software/firmware: 2030'],
    algorithms: ['ML-KEM-1024', 'ML-DSA-87', 'LMS/XMSS'],
    link: 'https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF',
    soon: true,
  },
  {
    id: 'eu',
    name: 'EU Roadmap',
    deadlines: ['High-risk: 2030', 'Complete: 2035'],
    algorithms: ['ML-KEM', 'ML-DSA', 'Hybrid TLS'],
    link: 'https://www.enisa.europa.eu/publications/post-quantum-cryptography-current-state-and-quantum-mitigation',
    soon: true,
  },
  {
    id: 'india',
    name: 'India DST',
    deadlines: ['Foundations: 2028', 'High-priority: 2030', 'Complete: 2033'],
    algorithms: ['ML-KEM', 'ML-DSA', 'CBOM required'],
    link: 'https://dst.gov.in/national-quantum-mission',
  },
];

export function Compliance() {
  const [selected, setSelected] = useState('nist');
  const profile = profiles.find((p) => p.id === selected)!;

  return (
    <section className="section" id="compliance">
      <div className="container">
        <div className="mb-12">
          <h2 className="section-heading">Compliance profiles</h2>
          <p className="section-subheading">
            Switch standards with a single flag. Same findings, different deadlines.
          </p>
        </div>

        {/* Selectable chips */}
        <div className="flex flex-wrap gap-3 mb-8">
          {profiles.map((p) => (
            <button
              key={p.id}
              onClick={() => setSelected(p.id)}
              className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
                selected === p.id
                  ? 'bg-[var(--color-accent)] text-[var(--color-bg-primary)]'
                  : 'bg-[var(--color-bg-tertiary)] text-[var(--color-text-secondary)] hover:text-[var(--color-text-primary)]'
              }`}
            >
              {p.name}
              {p.soon && (
                <span className="ml-2 text-xs opacity-70">soon</span>
              )}
            </button>
          ))}
        </div>

        {/* Profile panel */}
        <div className="card p-6 md:p-8">
          <div className="flex flex-col md:flex-row md:items-start justify-between gap-6">
            <div>
              <div className="flex items-center gap-3 mb-4">
                <h3 className="text-xl font-display font-semibold text-[var(--color-text-primary)]">
                  {profile.name}
                </h3>
                <a
                  href={profile.link}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-[var(--color-text-tertiary)] hover:text-[var(--color-accent)] transition-colors"
                >
                  <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                  </svg>
                </a>
              </div>

              <div className="grid sm:grid-cols-2 gap-6">
                <div>
                  <h4 className="text-sm font-medium text-[var(--color-text-tertiary)] mb-2">Deadlines</h4>
                  <ul className="space-y-1">
                    {profile.deadlines.map((d) => (
                      <li key={d} className="text-sm text-[var(--color-text-secondary)]">
                        {d}
                      </li>
                    ))}
                  </ul>
                </div>
                <div>
                  <h4 className="text-sm font-medium text-[var(--color-text-tertiary)] mb-2">Required algorithms</h4>
                  <ul className="space-y-1">
                    {profile.algorithms.map((a) => (
                      <li key={a} className="text-sm text-[var(--color-accent)] font-mono">
                        {a}
                      </li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>

            <div className="code-block p-4 md:min-w-[280px]">
              <p className="text-xs text-[var(--color-text-tertiary)] mb-2">Usage</p>
              <code className="text-sm text-[var(--color-text-secondary)]">
                cipherqc scan . <span className="text-[var(--color-accent)]">--profile</span> {profile.id === 'nist' ? 'nist-ir-8547' : profile.id === 'cnsa' ? 'cnsa-2.0' : profile.id === 'india' ? 'india-dst' : 'eu-roadmap'}
              </code>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
