export type TicketStatus = "open" | "in_progress" | "resolved";
export type TicketCategory = "billing" | "outage" | "meter" | "general";

export interface Agent {
  id: number;
  name: string;
  email: string;
}

export interface Customer {
  id: number;
  name: string;
  account_number: string;
  email: string | null;
  phone: string | null;
}

export interface Ticket {
  id: number;
  customer_id: number;
  customer_name: string;
  subject: string;
  description: string;
  category: TicketCategory;
  status: TicketStatus;
  created_at: string;
  updated_at: string;
}

export interface StatusCounts {
  open: number;
  in_progress: number;
  resolved: number;
}

export interface TicketListResponse {
  items: Ticket[];
  counts: StatusCounts;
}

export interface Note {
  id: number;
  ticket_id: number;
  agent_id: number;
  agent_name: string;
  body: string;
  created_at: string;
}

export interface TicketDetail {
  ticket: Ticket;
  customer: Customer;
  notes: Note[];
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  agent: Agent;
}

export const STATUS_LABELS: Record<TicketStatus, string> = {
  open: "Open",
  in_progress: "In progress",
  resolved: "Resolved",
};

export const CATEGORY_LABELS: Record<TicketCategory, string> = {
  billing: "Billing issue",
  outage: "Power outage",
  meter: "Meter query",
  general: "General enquiry",
};
