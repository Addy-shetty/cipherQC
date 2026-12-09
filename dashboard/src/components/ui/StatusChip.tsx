type Status = 'quantum-safe' | 'needs-plan' | 'in-progress' | 'open' | 'fixed' | 'accepted';

interface StatusChipProps {
  status: Status;
}

const config: Record<Status, { bg: string; text: string; label: string }> = {
  'quantum-safe': {
    bg: 'bg-[var(--color-safe)]/10',
    text: 'text-[var(--color-safe)]',
    label: 'Quantum-safe',
  },
  'needs-plan': {
    bg: 'bg-[var(--color-warning)]/10',
    text: 'text-[var(--color-warning)]',
    label: 'Needs plan',
  },
  'in-progress': {
    bg: 'bg-[var(--color-accent)]/10',
    text: 'text-[var(--color-accent)]',
    label: 'In progress',
  },
  open: {
    bg: 'bg-[var(--color-bg-tertiary)]',
    text: 'text-[var(--color-text-secondary)]',
    label: 'Open',
  },
  fixed: {
    bg: 'bg-[var(--color-safe)]/10',
    text: 'text-[var(--color-safe)]',
    label: 'Fixed',
  },
  accepted: {
    bg: 'bg-[var(--color-text-tertiary)]/10',
    text: 'text-[var(--color-text-tertiary)]',
    label: 'Accepted risk',
  },
};

export function StatusChip({ status }: StatusChipProps) {
  const c = config[status];
  return (
    <span className={`inline-flex items-center px-2 py-0.5 text-xs font-medium rounded ${c.bg} ${c.text}`}>
      {c.label}
    </span>
  );
}
