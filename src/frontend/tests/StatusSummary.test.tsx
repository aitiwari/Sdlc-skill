import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { StatusSummary } from "../src/components/dashboard/StatusSummary";

describe("StatusSummary", () => {
  it("renders the count for each status", () => {
    render(<StatusSummary counts={{ open: 3, in_progress: 1, resolved: 5 }} />);

    expect(screen.getByText("Open")).toBeInTheDocument();
    expect(screen.getByText("3")).toBeInTheDocument();
    expect(screen.getByText("In progress")).toBeInTheDocument();
    expect(screen.getByText("1")).toBeInTheDocument();
    expect(screen.getByText("Resolved")).toBeInTheDocument();
    expect(screen.getByText("5")).toBeInTheDocument();
  });

  it("renders zero counts without crashing", () => {
    render(<StatusSummary counts={{ open: 0, in_progress: 0, resolved: 0 }} />);
    expect(screen.getByTestId("status-summary")).toBeInTheDocument();
  });
});
