import { Link, Outlet, useLocation } from "react-router-dom";

const nav = [
  { to: "/", label: "Upload" },
  { to: "/compare", label: "Comparison" },
  { to: "/admin", label: "Admin" },
];

export default function App() {
  const { pathname } = useLocation();
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="border-b bg-white shadow-sm">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-4">
          <Link to="/" className="text-lg font-semibold text-indigo-700">
            Universal Skill Graph
          </Link>
          <nav className="flex gap-4 text-sm">
            {nav.map((item) => (
              <Link
                key={item.to}
                to={item.to}
                className={`rounded px-3 py-1 ${pathname === item.to ? "bg-indigo-100 text-indigo-700" : "text-slate-700 hover:text-indigo-700"}`}
              >
                {item.label}
              </Link>
            ))}
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-6xl px-4 py-8">
        <Outlet />
      </main>
    </div>
  );
}

