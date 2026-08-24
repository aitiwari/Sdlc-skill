import { useState, type FormEvent } from "react";
import { Button } from "../common/Button";

interface NoteFormProps {
  onSubmit: (body: string) => Promise<void>;
}

export function NoteForm({ onSubmit }: NoteFormProps) {
  const [body, setBody] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    if (body.trim().length === 0) {
      setError("Note cannot be empty.");
      return;
    }
    setError(null);
    setIsSubmitting(true);
    try {
      await onSubmit(body.trim());
      setBody("");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not add note");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <form onSubmit={(e) => void handleSubmit(e)} className="flex flex-col gap-2">
      <label htmlFor="note-body" className="text-sm font-medium text-slate-700">
        Add a note
      </label>
      <textarea
        id="note-body"
        rows={3}
        value={body}
        onChange={(e) => setBody(e.target.value)}
        placeholder="What did you find out or do for this customer?"
        className="rounded-md border border-slate-300 px-3 py-2 text-sm text-slate-900 outline-none focus:ring-2 focus:ring-brand-400"
      />
      {error && (
        <span role="alert" className="text-xs text-red-600">
          {error}
        </span>
      )}
      <div>
        <Button type="submit" disabled={isSubmitting}>
          {isSubmitting ? "Adding…" : "Add note"}
        </Button>
      </div>
    </form>
  );
}
