import { useState } from "react";
import { NavLink, Outlet } from "react-router-dom";
import {
  BarChart3,
  Bot,
  Briefcase,
  Code2,
  Cpu,
  LayoutDashboard,
  Menu,
  RotateCcw,
  Settings,
  Swords,
  Terminal,
  X,
} from "lucide-react";

const NAV_ITEMS = [
  { to: "/", label: "Dashboard", icon: LayoutDashboard, end: true },
  { to: "/python", label: "Python Mastery Academy", icon: Code2 },
  { to: "/dsa", label: "DSA Academy", icon: Cpu },
  { to: "/playground", label: "Coding Playground", icon: Terminal },
  { to: "/practice", label: "Practice Arena", icon: Swords },
  { to: "/revision", label: "Revision Centre", icon: RotateCcw },
  { to: "/tutor", label: "AI Personal Tutor", icon: Bot },
  { to: "/career", label: "Career Preparation", icon: Briefcase },
  { to: "/analytics", label: "Progress & Analytics", icon: BarChart3 },
  { to: "/settings", label: "Settings", icon: Settings },
];

export function Layout() {
  const [mobileOpen, setMobileOpen] = useState(false);

  const sidebarContent = (
    <div className="flex h-full flex-col">
      <div className="flex items-center gap-3 border-b border-[#22222c] px-5 py-5">
        <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-[#facc15] font-mono text-sm font-bold text-[#0b0b0e]">
          PY
        </div>
        <div className="min-w-0">
          <div className="truncate text-sm font-semibold tracking-tight text-[#f4f4f6]">
            Coding Academy
          </div>
          <div className="truncate text-[11px] text-[#9ca3af]">
            Python • DSA • SWE Prep
          </div>
        </div>
      </div>

      <nav className="flex-1 space-y-1 overflow-y-auto px-3 py-4">
        {NAV_ITEMS.map(({ to, label, icon: Icon, end }) => (
          <NavLink
            key={to}
            to={to}
            end={end}
            onClick={() => setMobileOpen(false)}
            className={({ isActive }) =>
              `group flex items-center gap-3 rounded-xl px-3 py-2.5 text-[13px] font-medium transition-colors ${
                isActive
                  ? "bg-[#facc15]/12 text-[#facc15] border border-[#facc15]/25"
                  : "text-[#9ca3af] border border-transparent hover:bg-[#1a1a22] hover:text-[#f4f4f6]"
              }`
            }
          >
            <Icon className="h-4 w-4 shrink-0" />
            <span className="truncate">{label}</span>
          </NavLink>
        ))}
      </nav>

      <div className="border-t border-[#22222c] px-4 py-4">
        <div className="rounded-xl border border-[#262631] bg-[#16161d] p-3">
          <div className="text-[11px] font-medium uppercase tracking-wider text-[#9ca3af]">
            Target Track
          </div>
          <div className="mt-1 text-xs font-semibold text-[#f4f4f6]">
            Google SWE (Python)
          </div>
          <div className="mt-1 text-[11px] text-[#6b7280]">
            Python • DSA • SWE Ready
          </div>
        </div>
      </div>
    </div>
  );

  return (
    <div className="flex min-h-screen bg-[#0b0b0e] text-[#f4f4f6]">
      {/* Desktop Sidebar */}
      <aside className="hidden w-64 shrink-0 border-r border-[#22222c] bg-[#0f0f14] lg:sticky lg:top-0 lg:block lg:h-screen">
        {sidebarContent}
      </aside>

      {/* Mobile Drawer */}
      {mobileOpen ? (
        <div className="fixed inset-0 z-50 flex lg:hidden">
          <div
            className="fixed inset-0 bg-black/70 backdrop-blur-sm"
            onClick={() => setMobileOpen(false)}
          />
          <aside className="relative z-10 h-full w-72 border-r border-[#22222c] bg-[#0f0f14]">
            <button
              aria-label="Close navigation"
              onClick={() => setMobileOpen(false)}
              className="absolute right-3 top-4 rounded-lg p-1.5 text-[#9ca3af] hover:bg-[#1c1c25] hover:text-white"
            >
              <X className="h-5 w-5" />
            </button>
            {sidebarContent}
          </aside>
        </div>
      ) : null}

      {/* Main Content */}
      <div className="flex min-w-0 flex-1 flex-col">
        <header className="sticky top-0 z-30 flex h-14 items-center justify-between border-b border-[#22222c] bg-[#0b0b0e]/90 px-4 backdrop-blur lg:hidden">
          <button
            aria-label="Open navigation"
            onClick={() => setMobileOpen(true)}
            className="rounded-lg border border-[#262631] p-1.5 text-[#f4f4f6] hover:bg-[#1a1a22]"
          >
            <Menu className="h-5 w-5" />
          </button>
          <span className="text-sm font-semibold">Personal Coding Academy</span>
          <div className="h-8 w-8 rounded-lg bg-[#facc15] flex items-center justify-center font-mono text-xs font-bold text-[#0b0b0e]">
            PY
          </div>
        </header>

        <main className="mx-auto w-full max-w-7xl flex-1 px-4 py-6 sm:px-6 lg:px-8 lg:py-8">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
