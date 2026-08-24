import { useEffect, useState } from "react";
import { searchCustomers } from "../api/customers";
import { EmptyState } from "../components/common/EmptyState";
import { ErrorBanner } from "../components/common/ErrorBanner";
import { Input } from "../components/common/Input";
import { LoadingState } from "../components/common/LoadingState";
import type { Customer } from "../types";

export function CustomerLookupPage() {
  const [query, setQuery] = useState("");
  const [debouncedQuery, setDebouncedQuery] = useState("");
  const [results, setResults] = useState<Customer[] | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const timeout = setTimeout(() => setDebouncedQuery(query), 300);
    return () => clearTimeout(timeout);
  }, [query]);

  useEffect(() => {
    if (!debouncedQuery.trim()) {
      setResults(null);
      return;
    }
    let cancelled = false;
    setIsLoading(true);
    setError(null);
    searchCustomers(debouncedQuery)
      .then((res) => {
        if (!cancelled) setResults(res.items);
      })
      .catch((err: unknown) => {
        if (!cancelled) setError(err instanceof Error ? err.message : "Search failed");
      })
      .finally(() => {
        if (!cancelled) setIsLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [debouncedQuery]);

  return (
    <div className="mx-auto max-w-2xl">
      <h1 className="mb-4 text-xl font-semibold text-slate-900">Customer lookup</h1>

      <Input
        id="customer-lookup-search"
        label="Account number or name"
        placeholder="e.g. SP-100234 or Margaret Wallace"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />

      <div className="mt-4">
        {error && <ErrorBanner message={error} />}
        {isLoading && <LoadingState message="Searching…" />}
        {!isLoading &&
          !error &&
          results !== null &&
          (results.length === 0 ? (
            <EmptyState message="No customer found for that search." />
          ) : (
            <ul data-testid="customer-lookup-results" className="flex flex-col gap-3">
              {results.map((customer) => (
                <li
                  key={customer.id}
                  className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm"
                >
                  <p className="font-medium text-slate-900">{customer.name}</p>
                  <p className="text-sm text-slate-500">{customer.account_number}</p>
                  {customer.email && <p className="text-sm text-slate-500">{customer.email}</p>}
                  {customer.phone && <p className="text-sm text-slate-500">{customer.phone}</p>}
                </li>
              ))}
            </ul>
          ))}
        {!isLoading && !error && results === null && (
          <p className="text-sm text-slate-400">Start typing to search for a customer.</p>
        )}
      </div>
    </div>
  );
}
