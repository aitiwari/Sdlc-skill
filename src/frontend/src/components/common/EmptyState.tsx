export function EmptyState({ message }: { message: string }) {
  return (
    <div
      data-testid="empty-state"
      className="rounded-md border border-dashed border-slate-300 p-8 text-center text-sm text-slate-500"
    >
      {message}
    </div>
  );
}
