import { apiClient } from "./client";
import type { TokenResponse } from "../types";

export function login(email: string, password: string): Promise<TokenResponse> {
  return apiClient.post<TokenResponse>("/auth/login", { email, password });
}

export function logout(): Promise<{ status: string }> {
  return apiClient.post<{ status: string }>("/auth/logout");
}
