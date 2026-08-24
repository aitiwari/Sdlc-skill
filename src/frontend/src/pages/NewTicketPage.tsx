import { useEffect, useState, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { searchCustomers } from "../api/customers";
import { createTicket } from "../api/tickets";
import { Button } from "../components/common/Button";
import { ErrorBanner } from "../components/common/ErrorBanner";
import { Input } from "../components/common/Input";
import { Select } from "../components/common/Select";
import { CATEGORY_LABELS, type Customer, type TicketCategory } from "../types";

interface FieldErrors {
  customer?: string;
  subject?: string;
  description?: string;
}

export function NewTicketPage() {
  const navigate = useNavigate();

  const [customerQuery, setCustomerQuery] = useState("");
  const [customerResults, setCustomerResults] = useState<Customer[]>([]);
  const [selectedCustomer, setSelectedCustomer] = useState<Customer | null>(null);

  const [subject, setSubject] = useState("");
  const [description, setDescription] = useState("");
  const [category, setCategory] = useState<TicketCategory>("general");

  const [fieldErrors, setFieldErrors] = useState<FieldErrors>({});
  const [formError, setFormError] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    if (customerQuery.trim().length < 2 || selectedCustomer) {
      setCustomerResults([]);
      return;
    }
    const timeout = setTimeout(() => {
      searchCustomers(customerQuery)
        .then((res) => setCustomerResults(res.items))
        .catch(() => setCustomerResults([]));
    }, 250);
    return () => clearTimeout(timeout);
  }, [customerQuery, selectedCustomer]);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();

    const nextFieldErrors: FieldErrors = {};
    if (!selectedCustomer) nextFieldErrors.customer = "Choose a customer for this ticket.";
    if (!subject.trim()) nextFieldErrors.subject = "Subject is required.";
    if (!description.trim()) nextFieldErrors.description = "Description is required.";
    setFieldErrors(nextFieldErrors);
    if (Object.keys(nextFieldErrors).length > 0 || !selectedCustomer) return;

    setFormError(null);
    setIsSubmitting(true);
    try {
      const ticket = await createTicket({
        customer_id: selectedCustomer.id,
        subject: subject.trim(),
        description: description.trim(),
        category,
      });
      navigate(`/tickets/${ticket.id}`);
    } catch (err) {
      setFormError(err instanceof Error ? err.message : "Could not create ticket");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <div className="mx-auto max-w-xl">
      <h1 className="mb-4 text-xl font-semibold text-slate-900">New ticket</h1>

      <form onSubmit={(e) => void handleSubmit(e)} className="flex flex-col gap-4" noValidate>
        <div className="flex flex-col gap-1">
          <Input
            id="customer-search"
            label="Customer"
            placeholder="Search by name or account number"
            value={selectedCustomer ? selectedCustomer.name : customerQuery}
            error={fieldErrors.customer}
            onChange={(e) => {
              setSelectedCustomer(null);
              setCustomerQuery(e.target.value);
            }}
          />
          {!selectedCustomer && customerResults.length > 0 && (
            <ul
              data-testid="customer-results"
              className="rounded-md border border-slate-200 bg-white shadow-sm"
            >
              {customerResults.map((c) => (
                <li key={c.id}>
                  <button
                    type="button"
                    onClick={() => {
                      setSelectedCustomer(c);
                      setCustomerResults([]);
                    }}
                    className="block w-full px-3 py-2 text-left text-sm hover:bg-brand-50"
                  >
                    {c.name} · {c.account_number}
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>

        <Input
          id="subject"
          label="Subject"
          value={subject}
          error={fieldErrors.subject}
          onChange={(e) => setSubject(e.target.value)}
        />

        <div className="flex flex-col gap-1">
          <label htmlFor="description" className="text-sm font-medium text-slate-700">
            Description
          </label>
          <textarea
            id="description"
            rows={5}
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className={`rounded-md border px-3 py-2 text-sm text-slate-900 outline-none focus:ring-2 focus:ring-brand-400 ${
              fieldErrors.description ? "border-red-400" : "border-slate-300"
            }`}
          />
          {fieldErrors.description && (
            <span className="text-xs text-red-600">{fieldErrors.description}</span>
          )}
        </div>

        <Select
          id="category"
          label="Category"
          value={category}
          onChange={(e) => setCategory(e.target.value as TicketCategory)}
        >
          {Object.entries(CATEGORY_LABELS).map(([value, labelText]) => (
            <option key={value} value={value}>
              {labelText}
            </option>
          ))}
        </Select>

        {formError && <ErrorBanner message={formError} />}

        <div>
          <Button type="submit" disabled={isSubmitting}>
            {isSubmitting ? "Creating…" : "Create ticket"}
          </Button>
        </div>
      </form>
    </div>
  );
}
