import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import * as customersApi from "../src/api/customers";
import * as ticketsApi from "../src/api/tickets";
import { NewTicketPage } from "../src/pages/NewTicketPage";

vi.mock("../src/api/customers");
vi.mock("../src/api/tickets");

const mockedSearchCustomers = vi.mocked(customersApi.searchCustomers);
const mockedCreateTicket = vi.mocked(ticketsApi.createTicket);

function renderPage() {
  return render(
    <MemoryRouter>
      <NewTicketPage />
    </MemoryRouter>
  );
}

describe("NewTicketPage", () => {
  beforeEach(() => {
    mockedSearchCustomers.mockReset();
    mockedCreateTicket.mockReset();
  });

  it("shows validation errors and does not submit when the form is empty", async () => {
    const user = userEvent.setup();
    renderPage();

    await user.click(screen.getByRole("button", { name: /create ticket/i }));

    expect(await screen.findByText("Choose a customer for this ticket.")).toBeInTheDocument();
    expect(screen.getByText("Subject is required.")).toBeInTheDocument();
    expect(screen.getByText("Description is required.")).toBeInTheDocument();
    expect(mockedCreateTicket).not.toHaveBeenCalled();
  });

  it("searches, selects a customer and submits a valid ticket", async () => {
    const user = userEvent.setup();
    mockedSearchCustomers.mockResolvedValue({
      items: [
        { id: 1, name: "Margaret Wallace", account_number: "SP-100234", email: null, phone: null },
      ],
    });
    mockedCreateTicket.mockResolvedValue({
      id: 7,
      customer_id: 1,
      customer_name: "Margaret Wallace",
      subject: "Billing query",
      description: "Wants an itemised bill.",
      category: "billing",
      status: "open",
      created_at: "2026-08-24T00:00:00Z",
      updated_at: "2026-08-24T00:00:00Z",
    });

    renderPage();

    await user.type(screen.getByLabelText("Customer"), "Wallace");
    await waitFor(() => expect(screen.getByTestId("customer-results")).toBeInTheDocument());
    await user.click(screen.getByRole("button", { name: /Margaret Wallace/i }));

    await user.type(screen.getByLabelText("Subject"), "Billing query");
    await user.type(screen.getByLabelText("Description"), "Wants an itemised bill.");
    await user.click(screen.getByRole("button", { name: /create ticket/i }));

    await waitFor(() =>
      expect(mockedCreateTicket).toHaveBeenCalledWith({
        customer_id: 1,
        subject: "Billing query",
        description: "Wants an itemised bill.",
        category: "general",
      })
    );
  });
});
