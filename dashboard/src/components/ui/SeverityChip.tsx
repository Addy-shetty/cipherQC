interface SeverityChipProps {
  severity: 'Critical' | 'High' | 'Medium' | 'Low';
  count?: number;
}

const config = {
  Critical: {
    bg: 'bg-[var(--color-critical)]/10',
    text: 'text-[var(--color-critical)]',
    border: 'border-[var(--color-critical)]/20',
    icon: '⚠',
  },
  High: {
    bg: 'bg-[var(--color-high)]/10',
    text: 'text-[var(--color-high)]',
    border: 'border-[var(--color-high)]/20',
    icon: '',
  },
  Medium: {
    bg: 'bg-[var(--color-medium)]/10',
    text: 'text-[var(--color-medium)]',
    border: 'border-[var(--color-medium)]/20',
    icon: '',
  },
  Low: {
    bg: 'bg-[var(--color-low)]/10',
    text: 'text-[var(--color-low)]',
    border: 'border-[var(--color-low)]/20',
    icon: '',
  },
};

export function SeverityChip({ severity, count }: SeverityChipProps) {
  const c = config[severity];
  return (
    <span className={`inline-flex items-center gap-1.5 px-2 py-0.5 text-xs font-medium rounded border ${c.bg} ${c.text} ${c.border}`}>
      {c.icon && <span>{c.icon}</span>}
      {severity}
      {count !== undefined && <span className="ml-1 opacity-70">({count})</span>}
    </span>
  );
}
