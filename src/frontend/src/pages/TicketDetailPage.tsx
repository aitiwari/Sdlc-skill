import { useCallback, useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { addNote, getTicket, updateTicketCategory, updateTicketStatus } from "../api/tickets";
import { ErrorBanner } from "../components/common/ErrorBanner";
import { LoadingState } from "../components/common/LoadingState";
import { Select } from "../components/common/Select";
import { NoteForm } from "../components/ticket/NoteForm";
import { NoteHistory } from "../components/ticket/NoteHistory";
import { StatusControl } from "../components/ticket/StatusControl";
import { CATEGORY_LABELS, type TicketCategory, type TicketDetail } from "../types";

export function TicketDetailPage() {
  const { id } = useParams<{ id: string }>();
  const ticketId = Number(id);

  const [detail, setDetail] = useState<TicketDetail | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [categoryError, setCategoryError] = useState<string | null>(null);

  const load = useCallback(() => {
    setIsLoading(true);
    setError(null);
    return getTicket(ticketId)
      .then(setDetail)
      .catch((err: unknown) => {
        setError(err instanceof Error ? err.message : "Could not load ticket");
      })
      .finally(() => setIsLoading(false));
  }, [ticketId]);

  useEffect(() => {
    void load();
  }, [load]);

  if (isLoading) return <LoadingState message="Loading ticket…" />;
  if (error) return <ErrorBanner message={error} />;
  if (!detail) return <ErrorBanner message="Ticket not found." />;

  const { ticket, customer, notes } = detail;

  return (
    <div className="flex flex-col gap-6">
      <div>
        <Link to="/dashboard" className="text-sm text-brand-500 hover:underline">
          ← Back to dashboard
        </Link>
        <h1 className="mt-1 text-xl font-semibold text-slate-900">
          #{ticket.id} — {ticket.subject}
        </h1>
      </div>

      <div className="grid grid-cols-1 gap-6 md:grid-cols-3">
        <section className="md:col-span-2 flex flex-col gap-4">
          <div className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
            <h2 className="mb-2 text-sm font-semibold uppercase tracking-wide text-slate-500">
              Issue description
            </h2>
            <p className="text-sm text-slate-800 whitespace-pre-wrap">{ticket.description}</p>
          </div>

          <div className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
            <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
              Notes
            </h2>
            <div className="mb-4">
              <NoteHistory notes={notes} />
            </div>
            <NoteForm
              onSubmit={async (body) => {
                await addNote(ticket.id, body);
                await load();
              }}
            />
          </div>
        </section>

        <aside className="flex flex-col gap-4">
          <div className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
            <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
              Ticket
            </h2>
            <div className="flex flex-col gap-3">
              <StatusControl
                status={ticket.status}
                onChange={async (status) => {
                  await updateTicketStatus(ticket.id, status);
                  await load();
                }}
              />
              <div className="flex flex-col gap-1">
                <Select
                  id="ticket-category"
                  label="Category"
                  value={ticket.category}
                  onChange={(e) => {
                    setCategoryError(null);
                    updateTicketCategory(ticket.id, e.target.value as TicketCategory)
                      .then(() => load())
                      .catch((err: unknown) =>
                        setCategoryError(
                          err instanceof Error ? err.message : "Could not update category"
                        )
                      );
                  }}
                >
                  {Object.entries(CATEGORY_LABELS).map(([value, labelText]) => (
                    <option key={value} value={value}>
                      {labelText}
                    </option>
                  ))}
                </Select>
                {categoryError && (
                  <span role="alert" className="text-xs text-red-600">
                    {categoryError}
                  </span>
                )}
              </div>
            </div>
          </div>

          <div className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
            <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
              Customer
            </h2>
            <dl className="flex flex-col gap-2 text-sm">
              <div>
                <dt className="text-slate-500">Name</dt>
                <dd className="font-medium text-slate-900">{customer.name}</dd>
              </div>
              <div>
                <dt className="text-slate-500">Account number</dt>
                <dd className="font-medium text-slate-900">{customer.account_number}</dd>
              </div>
              {customer.email && (
                <div>
                  <dt className="text-slate-500">Email</dt>
                  <dd className="text-slate-900">{customer.email}</dd>
                </div>
              )}
              {customer.phone && (
                <div>
                  <dt className="text-slate-500">Phone</dt>
                  <dd className="text-slate-900">{customer.phone}</dd>
                </div>
              )}
            </dl>
          </div>
        </aside>
      </div>
    </div>
  );
}
