interface KpiCardProps {
  label: string;
  value: string | number;
  subtext?: string;
  trend?: { direction: 'up' | 'down'; value: string };
  variant?: 'default' | 'safe' | 'warning' | 'critical';
}

export function KpiCard({ label, value, subtext, trend, variant = 'default' }: KpiCardProps) {
  const variantStyles = {
    default: '',
    safe: 'border-l-4 border-l-[var(--color-safe)]',
    warning: 'border-l-4 border-l-[var(--color-warning)]',
    critical: 'border-l-4 border-l-[var(--color-critical)]',
  };

  return (
    <div className={`bg-[var(--color-bg-secondary)] border border-[var(--color-border)] rounded-lg p-4 ${variantStyles[variant]}`}>
      <div className="text-xs text-[var(--color-text-tertiary)] uppercase tracking-wider mb-2">
        {label}
      </div>
      <div className="flex items-baseline gap-2">
        <span className="text-2xl font-semibold text-[var(--color-text-primary)]">{value}</span>
        {trend && (
          <span className={`text-sm flex items-center gap-0.5 ${
            trend.direction === 'up' ? 'text-[var(--color-safe)]' : 'text-[var(--color-critical)]'
          }`}>
            {trend.direction === 'up' ? '↑' : '↓'} {trend.value}
          </span>
        )}
      </div>
      {subtext && (
        <div className="text-xs text-[var(--color-text-tertiary)] mt-1">{subtext}</div>
      )}
    </div>
  );
}
