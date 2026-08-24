export function LoadingState({ message = "Loading…" }: { message?: string }) {
  return (
    <div data-testid="loading-state" className="p-8 text-center text-sm text-slate-500">
      {message}
    </div>
  );
}
