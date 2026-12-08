export default function DashboardHome() {
  return (
    <div className="min-h-screen bg-background p-8">
      <h1 className="text-2xl font-semibold text-foreground mb-4">
        CipherQC Dashboard
      </h1>
      <p className="text-text-secondary">
        Dashboard UI coming in M3 milestone.
      </p>
      <div className="mt-8 grid grid-cols-2 gap-4 max-w-md">
        <div className="p-4 rounded-lg bg-bg-secondary border">
          <span className="text-safe font-medium">Safe</span>
        </div>
        <div className="p-4 rounded-lg bg-bg-secondary border">
          <span className="text-warning font-medium">Warning</span>
        </div>
        <div className="p-4 rounded-lg bg-bg-secondary border">
          <span className="text-critical font-medium">Critical</span>
        </div>
        <div className="p-4 rounded-lg bg-bg-secondary border">
          <span className="text-accent font-medium">Accent</span>
        </div>
      </div>
    </div>
  );
}
