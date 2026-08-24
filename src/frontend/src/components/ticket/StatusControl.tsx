import { useState } from "react";
import type { TicketStatus } from "../../types";
import { Select } from "../common/Select";

interface StatusControlProps {
  status: TicketStatus;
  onChange: (status: TicketStatus) => Promise<void>;
}

export function StatusControl({ status, onChange }: StatusControlProps) {
  const [isSaving, setIsSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleChange(next: TicketStatus) {
    setIsSaving(true);
    setError(null);
    try {
      await onChange(next);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not update status");
    } finally {
      setIsSaving(false);
    }
  }

  return (
    <div className="flex flex-col gap-1">
      <Select
        id="ticket-status"
        label="Status"
        value={status}
        disabled={isSaving}
        onChange={(e) => void handleChange(e.target.value as TicketStatus)}
      >
        <option value="open">Open</option>
        <option value="in_progress">In progress</option>
        <option value="resolved">Resolved</option>
      </Select>
      {error && (
        <span role="alert" className="text-xs text-red-600">
          {error}
        </span>
      )}
    </div>
  );
}
