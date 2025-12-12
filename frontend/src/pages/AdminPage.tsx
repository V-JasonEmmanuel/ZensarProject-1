import { useState } from "react";

type PendingSkill = { original: string; suggestion: string };

const seedPending: PendingSkill[] = [
  { original: "pyhton", suggestion: "python" },
  { original: "react js", suggestion: "react" },
];

export function AdminPage() {
  const [pending, setPending] = useState<PendingSkill[]>(seedPending);

  const accept = (s: PendingSkill) => {
    setPending((p) => p.filter((x) => x.original !== s.original));
  };

  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-2xl font-semibold">Admin / Feedback</h1>
        <p className="text-sm text-slate-600">Resolve provisional skills and apply user feedback to the Universal Skill Graph.</p>
      </div>
      <div className="rounded-lg border bg-white shadow-sm">
        <table className="min-w-full text-sm">
          <thead className="bg-slate-100 text-left">
            <tr>
              <th className="px-4 py-2">Original</th>
              <th className="px-4 py-2">Suggested</th>
              <th className="px-4 py-2">Action</th>
            </tr>
          </thead>
          <tbody>
            {pending.map((p) => (
              <tr key={p.original} className="border-t">
                <td className="px-4 py-2">{p.original}</td>
                <td className="px-4 py-2">{p.suggestion}</td>
                <td className="px-4 py-2">
                  <button onClick={() => accept(p)} className="rounded bg-indigo-600 px-3 py-1 text-white">
                    Accept
                  </button>
                </td>
              </tr>
            ))}
            {!pending.length && (
              <tr>
                <td className="px-4 py-4 text-slate-500" colSpan={3}>
                  No pending corrections.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
      <div className="rounded-lg border bg-slate-50 p-4 text-sm text-slate-600">
        Hook this table to `/api/feedback` and a skills review store to make admin actions persistent.
      </div>
    </div>
  );
}

