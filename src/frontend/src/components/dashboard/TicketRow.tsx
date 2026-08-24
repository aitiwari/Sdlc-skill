import { Link } from "react-router-dom";
import type { Ticket } from "../../types";
import { CategoryBadge } from "../ticket/CategoryBadge";
import { StatusBadge } from "../ticket/StatusBadge";

function formatUpdatedAt(iso: string): string {
  return new Date(iso).toLocaleString(undefined, {
    dateStyle: "medium",
    timeStyle: "short",
  });
}

export function TicketRow({ ticket }: { ticket: Ticket }) {
  return (
    <tr data-testid="ticket-row" className="border-b border-slate-100 hover:bg-brand-50/40">
      <td className="px-4 py-3 text-sm text-slate-500">#{ticket.id}</td>
      <td className="px-4 py-3 text-sm font-medium text-slate-900">
        <Link to={`/tickets/${ticket.id}`} className="hover:text-brand-500 hover:underline">
          {ticket.subject}
        </Link>
      </td>
      <td className="px-4 py-3 text-sm text-slate-700">{ticket.customer_name}</td>
      <td className="px-4 py-3">
        <CategoryBadge category={ticket.category} />
      </td>
      <td className="px-4 py-3">
        <StatusBadge status={ticket.status} />
      </td>
      <td className="px-4 py-3 text-sm text-slate-500">{formatUpdatedAt(ticket.updated_at)}</td>
    </tr>
  );
}
