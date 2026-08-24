import { STATUS_LABELS, type TicketStatus } from "../../types";

// Tailwind scans for whole class strings, so each status maps to a fully
// static class list rather than being built with template interpolation.
const STATUS_CLASSES: Record<TicketStatus, string> = {
  open: "bg-status-open-bg text-status-open",
  in_progress: "bg-status-in_progress-bg text-status-in_progress",
  resolved: "bg-status-resolved-bg text-status-resolved",
};

export function StatusBadge({ status }: { status: TicketStatus }) {
  return (
    <span
      data-testid="status-badge"
      className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ${STATUS_CLASSES[status]}`}
    >
      {STATUS_LABELS[status]}
    </span>
  );
}
