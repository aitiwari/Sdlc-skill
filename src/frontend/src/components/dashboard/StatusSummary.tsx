import type { StatusCounts } from "../../types";

const TILES: { key: keyof StatusCounts; label: string }[] = [
  { key: "open", label: "Open" },
  { key: "in_progress", label: "In progress" },
  { key: "resolved", label: "Resolved" },
];

export function StatusSummary({ counts }: { counts: StatusCounts }) {
  return (
    <div data-testid="status-summary" className="grid grid-cols-3 gap-4">
      {TILES.map((tile) => (
        <div key={tile.key} className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
          <p className="text-sm text-slate-500">{tile.label}</p>
          <p className="mt-1 text-2xl font-semibold text-brand-500">{counts[tile.key]}</p>
        </div>
      ))}
    </div>
  );
}
