import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { listTickets } from "../api/tickets";
import { Button } from "../components/common/Button";
import { ErrorBanner } from "../components/common/ErrorBanner";
import { LoadingState } from "../components/common/LoadingState";
import { StatusSummary } from "../components/dashboard/StatusSummary";
import { TicketFilters } from "../components/dashboard/TicketFilters";
import { TicketTable } from "../components/dashboard/TicketTable";
import type { StatusCounts, Ticket, TicketStatus } from "../types";

export function DashboardPage() {
  const [status, setStatus] = useState<TicketStatus | "">("");
  const [query, setQuery] = useState("");
  const [debouncedQuery, setDebouncedQuery] = useState("");

  const [tickets, setTickets] = useState<Ticket[] | null>(null);
  const [counts, setCounts] = useState<StatusCounts | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const timeout = setTimeout(() => setDebouncedQuery(query), 300);
    return () => clearTimeout(timeout);
  }, [query]);

  useEffect(() => {
    let cancelled = false;
    setIsLoading(true);
    setError(null);

    listTickets({ status: status || undefined, q: debouncedQuery || undefined })
      .then((response) => {
        if (cancelled) return;
        setTickets(response.items);
        setCounts(response.counts);
      })
      .catch((err: unknown) => {
        if (cancelled) return;
        setError(err instanceof Error ? err.message : "Could not load tickets");
      })
      .finally(() => {
        if (!cancelled) setIsLoading(false);
      });

    return () => {
      cancelled = true;
    };
  }, [status, debouncedQuery]);

  return (
    <div className="flex flex-col gap-6">
      <div className="flex items-center justify-between">
        <h1 className="text-xl font-semibold text-slate-900">Ticket dashboard</h1>
        <Link to="/tickets/new">
          <Button>New ticket</Button>
        </Link>
      </div>

      {counts && <StatusSummary counts={counts} />}

      <TicketFilters
        status={status}
        query={query}
        onStatusChange={setStatus}
        onQueryChange={setQuery}
      />

      {error && <ErrorBanner message={error} />}
      {isLoading && <LoadingState message="Loading tickets…" />}
      {!isLoading && !error && tickets && <TicketTable tickets={tickets} />}
    </div>
  );
}
