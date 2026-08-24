import type { TicketStatus } from "../../types";
import { Input } from "../common/Input";
import { Select } from "../common/Select";

interface TicketFiltersProps {
  status: TicketStatus | "";
  query: string;
  onStatusChange: (status: TicketStatus | "") => void;
  onQueryChange: (query: string) => void;
}

export function TicketFilters({
  status,
  query,
  onStatusChange,
  onQueryChange,
}: TicketFiltersProps) {
  return (
    <div className="flex flex-wrap items-end gap-3">
      <Select
        id="status-filter"
        label="Status"
        value={status}
        onChange={(e) => onStatusChange(e.target.value as TicketStatus | "")}
      >
        <option value="">All statuses</option>
        <option value="open">Open</option>
        <option value="in_progress">In progress</option>
        <option value="resolved">Resolved</option>
      </Select>
      <div className="min-w-[220px] flex-1">
        <Input
          id="ticket-search"
          label="Search"
          placeholder="Customer name or ticket ID"
          value={query}
          onChange={(e) => onQueryChange(e.target.value)}
        />
      </div>
    </div>
  );
}
