import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import { NoteForm } from "../src/components/ticket/NoteForm";

describe("NoteForm", () => {
  it("shows a validation error and does not submit when the note is empty", async () => {
    const user = userEvent.setup();
    const onSubmit = vi.fn();

    render(<NoteForm onSubmit={onSubmit} />);

    await user.click(screen.getByRole("button", { name: /add note/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent("Note cannot be empty.");
    expect(onSubmit).not.toHaveBeenCalled();
  });

  it("submits the trimmed note body and clears the field on success", async () => {
    const user = userEvent.setup();
    const onSubmit = vi.fn().mockResolvedValue(undefined);

    render(<NoteForm onSubmit={onSubmit} />);

    await user.type(screen.getByLabelText("Add a note"), "  Called the customer back.  ");
    await user.click(screen.getByRole("button", { name: /add note/i }));

    expect(onSubmit).toHaveBeenCalledWith("Called the customer back.");
    expect(await screen.findByLabelText("Add a note")).toHaveValue("");
  });
});
