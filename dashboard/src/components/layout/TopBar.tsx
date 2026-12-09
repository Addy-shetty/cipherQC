'use client';

import { useState } from 'react';

export function TopBar() {
  const [cmdOpen, setCmdOpen] = useState(false);

  return (
    <>
      <header className="h-14 bg-[var(--color-bg-primary)] border-b border-[var(--color-border)] flex items-center justify-between px-6">
        {/* Left: Breadcrumb / Page context */}
        <div className="flex items-center gap-4">
          <button
            onClick={() => setCmdOpen(true)}
            className="flex items-center gap-2 px-3 py-1.5 text-sm text-[var(--color-text-tertiary)] bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg hover:border-[var(--color-text-tertiary)] transition-colors"
          >
            <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
            </svg>
            <span>Search...</span>
            <kbd className="ml-4 px-1.5 py-0.5 text-xs bg-[var(--color-bg-tertiary)] rounded">⌘K</kbd>
          </button>
        </div>

        {/* Right: Actions */}
        <div className="flex items-center gap-4">
          {/* Org switcher */}
          <button className="flex items-center gap-2 px-3 py-1.5 text-sm text-[var(--color-text-secondary)] hover:text-[var(--color-text-primary)] transition-colors">
            <span className="w-5 h-5 rounded bg-[var(--color-bg-tertiary)] flex items-center justify-center text-xs font-medium">
              A
            </span>
            <span>Acme Corp</span>
            <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
            </svg>
          </button>

          {/* Notifications */}
          <button className="p-2 text-[var(--color-text-tertiary)] hover:text-[var(--color-text-primary)] transition-colors relative">
            <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9" />
            </svg>
            <span className="absolute top-1 right-1 w-2 h-2 bg-[var(--color-critical)] rounded-full"></span>
          </button>

          {/* Profile */}
          <button className="w-8 h-8 rounded-full bg-[var(--color-bg-tertiary)] flex items-center justify-center text-sm font-medium text-[var(--color-text-secondary)]">
            U
          </button>
        </div>
      </header>

      {/* Command Palette - simplified placeholder */}
      {cmdOpen && (
        <div className="fixed inset-0 z-50 flex items-start justify-center pt-24 bg-black/50" onClick={() => setCmdOpen(false)}>
          <div
            className="w-full max-w-lg bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-xl shadow-xl overflow-hidden"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center gap-3 px-4 py-3 border-b border-[var(--color-border)]">
              <svg className="w-5 h-5 text-[var(--color-text-tertiary)]" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
              <input
                type="text"
                placeholder="Search findings, repos, actions..."
                className="flex-1 bg-transparent text-[var(--color-text-primary)] placeholder:text-[var(--color-text-tertiary)] outline-none"
                autoFocus
              />
              <kbd className="px-1.5 py-0.5 text-xs text-[var(--color-text-tertiary)] bg-[var(--color-bg-tertiary)] rounded">ESC</kbd>
            </div>
            <div className="p-2">
              <p className="px-3 py-2 text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider">Recent</p>
              <button className="w-full flex items-center gap-3 px-3 py-2 text-sm text-[var(--color-text-secondary)] hover:bg-[var(--color-bg-tertiary)] rounded-lg">
                <span className="w-6 h-6 rounded bg-yellow-500/10 text-yellow-500 flex items-center justify-center text-xs">M</span>
                ECDH key exchange - payments-api
              </button>
              <button className="w-full flex items-center gap-3 px-3 py-2 text-sm text-[var(--color-text-secondary)] hover:bg-[var(--color-bg-tertiary)] rounded-lg">
                <span className="w-6 h-6 rounded bg-yellow-500/10 text-yellow-500 flex items-center justify-center text-xs">M</span>
                RSA-2048 keygen - auth-service
              </button>
            </div>
          </div>
        </div>
      )}
    </>
  );
}
