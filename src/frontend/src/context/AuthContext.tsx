import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { login as loginRequest, logout as logoutRequest } from "../api/auth";
import { setAuthToken } from "../api/client";
import type { Agent } from "../types";

const STORAGE_KEY = "spcs.auth";

interface StoredAuth {
  token: string;
  agent: Agent;
}

interface AuthContextValue {
  agent: Agent | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

function readStoredAuth(): StoredAuth | null {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    return JSON.parse(raw) as StoredAuth;
  } catch {
    return null;
  }
}

export function AuthProvider({ children }: { children: ReactNode }) {
  const [agent, setAgent] = useState<Agent | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const stored = readStoredAuth();
    if (stored) {
      setAuthToken(stored.token);
      setAgent(stored.agent);
    }
    setIsLoading(false);
  }, []);

  const value = useMemo<AuthContextValue>(
    () => ({
      agent,
      isAuthenticated: agent !== null,
      isLoading,
      async login(email: string, password: string) {
        const response = await loginRequest(email, password);
        setAuthToken(response.access_token);
        setAgent(response.agent);
        localStorage.setItem(
          STORAGE_KEY,
          JSON.stringify({ token: response.access_token, agent: response.agent })
        );
      },
      async logout() {
        try {
          await logoutRequest();
        } finally {
          setAuthToken(null);
          setAgent(null);
          localStorage.removeItem(STORAGE_KEY);
        }
      },
    }),
    [agent, isLoading]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth(): AuthContextValue {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return context;
}
