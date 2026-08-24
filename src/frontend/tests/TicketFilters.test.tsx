import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { useState } from "react";
import { describe, expect, it, vi } from "vitest";
import { TicketFilters } from "../src/components/dashboard/TicketFilters";
import type { TicketStatus } from "../src/types";

// A small stateful wrapper so the controlled inputs behave like they would
// when actually wired to a parent's state.
function Harness({ onQueryChange }: { onQueryChange: (q: string) => void }) {
  const [status, setStatus] = useState<TicketStatus | "">("");
  const [query, setQuery] = useState("");

  return (
    <TicketFilters
      status={status}
      query={query}
      onStatusChange={setStatus}
      onQueryChange={(q) => {
        setQuery(q);
        onQueryChange(q);
      }}
    />
  );
}

describe("TicketFilters", () => {
  it("calls onStatusChange when a status is selected", async () => {
    const user = userEvent.setup();
    const onStatusChange = vi.fn();

    render(
      <TicketFilters status="" query="" onStatusChange={onStatusChange} onQueryChange={vi.fn()} />
    );

    await user.selectOptions(screen.getByLabelText("Status"), "open");
    expect(onStatusChange).toHaveBeenCalledWith("open");
  });

  it("calls onQueryChange with the accumulated search term as the user types", async () => {
    const user = userEvent.setup();
    const onQueryChange = vi.fn();

    render(<Harness onQueryChange={onQueryChange} />);

    await user.type(screen.getByLabelText("Search"), "Wallace");
    expect(onQueryChange).toHaveBeenLastCalledWith("Wallace");
  });
});
