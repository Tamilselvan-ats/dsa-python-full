import type { MasteryStatus } from "../types";

const STATUS_META: Record<
  MasteryStatus,
  { label: string; className: string }
> = {
  NOT_STARTED: {
    label: "Not Started",
    className: "bg-[#1e1e27] text-[#9ca3af] border-[#2e2e3b]",
  },
  IN_PROGRESS: {
    label: "In Progress",
    className: "bg-sky-500/10 text-sky-300 border-sky-500/25",
  },
  PRACTICING: {
    label: "Practicing",
    className: "bg-amber-500/10 text-amber-300 border-amber-500/25",
  },
  NEEDS_REVISION: {
    label: "Needs Revision",
    className: "bg-rose-500/10 text-rose-300 border-rose-500/25",
  },
  MASTERED: {
    label: "Mastered",
    className: "bg-[#facc15]/15 text-[#facc15] border-[#facc15]/35",
  },
};

export function MasteryBadge({ status }: { status: MasteryStatus }) {
  const meta = STATUS_META[status] ?? STATUS_META.NOT_STARTED;
  return (
    <span
      className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-[11px] font-medium tracking-wide ${meta.className}`}
    >
      {meta.label}
    </span>
  );
}

export function ProgressBar({
  percent,
  className = "",
}: {
  percent: number;
  className?: string;
}) {
  const clamped = Math.max(0, Math.min(100, percent));
  return (
    <div className={`h-2 w-full overflow-hidden rounded-full bg-[#22222c] ${className}`}>
      <div
        className="h-full rounded-full bg-[#facc15] transition-all duration-300"
        style={{ width: `${clamped}%` }}
      />
    </div>
  );
}

export function ProgressRing({
  percent,
  size = 84,
  stroke = 7,
  label,
}: {
  percent: number;
  size?: number;
  stroke?: number;
  label?: string;
}) {
  const clamped = Math.max(0, Math.min(100, percent));
  const r = (size - stroke) / 2;
  const circ = 2 * Math.PI * r;
  const offset = circ - (clamped / 100) * circ;
  return (
    <div className="relative inline-flex items-center justify-center" style={{ width: size, height: size }}>
      <svg width={size} height={size} className="-rotate-90">
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke="#262631"
          strokeWidth={stroke}
        />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke="#facc15"
          strokeWidth={stroke}
          strokeLinecap="round"
          strokeDasharray={circ}
          strokeDashoffset={offset}
          className="transition-all duration-500"
        />
      </svg>
      <div className="absolute flex flex-col items-center justify-center text-center">
        <span className="text-sm font-semibold text-[#f4f4f6]">{Math.round(clamped)}%</span>
        {label ? <span className="text-[10px] text-[#9ca3af]">{label}</span> : null}
      </div>
    </div>
  );
}

export function LoadingState({ label = "Loading..." }: { label?: string }) {
  return (
    <div className="flex min-h-[240px] items-center justify-center text-sm text-[#9ca3af]">
      <div className="flex items-center gap-3">
        <span className="h-4 w-4 animate-spin rounded-full border-2 border-[#363646] border-t-[#facc15]" />
        <span>{label}</span>
      </div>
    </div>
  );
}

export function ErrorBanner({ message, onRetry }: { message: string; onRetry?: () => void }) {
  return (
    <div className="rounded-xl border border-rose-500/30 bg-rose-500/10 p-4 text-sm text-rose-200">
      <div className="flex items-center justify-between gap-4">
        <p>{message}</p>
        {onRetry ? (
          <button
            onClick={onRetry}
            className="rounded-lg border border-rose-400/40 px-3 py-1 text-xs font-medium text-rose-100 hover:bg-rose-500/20"
          >
            Retry
          </button>
        ) : null}
      </div>
    </div>
  );
}

export function EmptyState({
  title,
  description,
  action,
}: {
  title: string;
  description: string;
  action?: React.ReactNode;
}) {
  return (
    <div className="flex flex-col items-center justify-center rounded-xl border border-dashed border-[#2c2c38] bg-[#101015] px-6 py-10 text-center">
      <h3 className="text-sm font-semibold text-[#f4f4f6]">{title}</h3>
      <p className="mt-1.5 max-w-md text-xs leading-relaxed text-[#9ca3af]">{description}</p>
      {action ? <div className="mt-4">{action}</div> : null}
    </div>
  );
}
