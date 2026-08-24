import type { Note } from "../../types";
import { EmptyState } from "../common/EmptyState";

function formatTimestamp(iso: string): string {
  return new Date(iso).toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" });
}

export function NoteHistory({ notes }: { notes: Note[] }) {
  if (notes.length === 0) {
    return <EmptyState message="No notes yet. Be the first to add context for this ticket." />;
  }

  return (
    <ul data-testid="note-history" className="flex flex-col gap-3">
      {notes.map((note) => (
        <li key={note.id} className="rounded-md border border-slate-200 bg-white p-3 shadow-sm">
          <div className="mb-1 flex items-center justify-between text-xs text-slate-500">
            <span className="font-medium text-brand-600">{note.agent_name}</span>
            <span>{formatTimestamp(note.created_at)}</span>
          </div>
          <p className="text-sm text-slate-800 whitespace-pre-wrap">{note.body}</p>
        </li>
      ))}
    </ul>
  );
}
