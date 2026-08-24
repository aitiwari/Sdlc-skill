import { apiClient } from "./client";
import type {
  Note,
  Ticket,
  TicketCategory,
  TicketDetail,
  TicketListResponse,
  TicketStatus,
} from "../types";

export function listTickets(params: {
  status?: TicketStatus;
  q?: string;
}): Promise<TicketListResponse> {
  return apiClient.get<TicketListResponse>("/tickets", {
    status_filter: params.status,
    q: params.q,
  });
}

export function getTicket(id: number): Promise<TicketDetail> {
  return apiClient.get<TicketDetail>(`/tickets/${id}`);
}

export function createTicket(payload: {
  customer_id: number;
  subject: string;
  description: string;
  category: TicketCategory;
}): Promise<Ticket> {
  return apiClient.post<Ticket>("/tickets", payload);
}

export function updateTicketStatus(id: number, status: TicketStatus): Promise<Ticket> {
  return apiClient.patch<Ticket>(`/tickets/${id}/status`, { status });
}

export function updateTicketCategory(id: number, category: TicketCategory): Promise<Ticket> {
  return apiClient.patch<Ticket>(`/tickets/${id}/category`, { category });
}

export function addNote(ticketId: number, body: string): Promise<Note> {
  return apiClient.post<Note>(`/tickets/${ticketId}/notes`, { body });
}
