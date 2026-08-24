import { apiClient } from "./client";
import type { Customer } from "../types";

interface CustomerListResponse {
  items: Customer[];
}

export function searchCustomers(q: string): Promise<CustomerListResponse> {
  return apiClient.get<CustomerListResponse>("/customers", { q });
}
