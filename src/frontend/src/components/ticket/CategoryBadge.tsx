import { CATEGORY_LABELS, type TicketCategory } from "../../types";

export function CategoryBadge({ category }: { category: TicketCategory }) {
  return (
    <span
      data-testid="category-badge"
      className="inline-flex items-center rounded-full border border-brand-200 bg-brand-50 px-2.5 py-0.5 text-xs font-medium text-brand-600"
    >
      {CATEGORY_LABELS[category]}
    </span>
  );
}
