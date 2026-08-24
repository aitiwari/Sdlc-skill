export function ErrorBanner({ message }: { message: string }) {
  return (
    <div
      data-testid="error-banner"
      role="alert"
      className="rounded-md border border-red-300 bg-red-50 px-4 py-3 text-sm text-red-700"
    >
      {message}
    </div>
  );
}
