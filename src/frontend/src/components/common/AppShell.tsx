import type { ReactNode } from "react";
import { NavLink } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";
import { Button } from "./Button";

const NAV_LINK_BASE =
  "rounded-md px-3 py-2 text-sm font-medium transition-colors text-brand-50/80 hover:bg-brand-600 hover:text-white";
const NAV_LINK_ACTIVE = "bg-brand-600 text-white";

export function AppShell({ children }: { children: ReactNode }) {
  const { agent, logout } = useAuth();

  return (
    <div className="flex min-h-screen flex-col">
      <header className="bg-brand-500">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-3">
          <div className="flex items-center gap-6">
            <span className="text-lg font-semibold text-white">
              Scottish Power <span className="text-accent-400">Support</span>
            </span>
            <nav className="flex gap-1">
              <NavLink
                to="/dashboard"
                className={({ isActive }) =>
                  `${NAV_LINK_BASE} ${isActive ? NAV_LINK_ACTIVE : ""}`
                }
              >
                Dashboard
              </NavLink>
              <NavLink
                to="/tickets/new"
                className={({ isActive }) =>
                  `${NAV_LINK_BASE} ${isActive ? NAV_LINK_ACTIVE : ""}`
                }
              >
                New ticket
              </NavLink>
              <NavLink
                to="/customers"
                className={({ isActive }) =>
                  `${NAV_LINK_BASE} ${isActive ? NAV_LINK_ACTIVE : ""}`
                }
              >
                Customer lookup
              </NavLink>
            </nav>
          </div>
          <div className="flex items-center gap-3">
            {agent && <span className="text-sm text-brand-50/90">{agent.name}</span>}
            <Button variant="secondary" onClick={() => void logout()}>
              Log out
            </Button>
          </div>
        </div>
      </header>
      <main className="mx-auto w-full max-w-6xl flex-1 px-4 py-6">{children}</main>
    </div>
  );
}
