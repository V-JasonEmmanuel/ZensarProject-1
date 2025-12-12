import { useEffect, useState } from "react";

type Row = { method: string; accuracy: number; precision: number; recall: number; f1: number };

const demoRows: Row[] = [
  { method: "graph_usg", accuracy: 0.82, precision: 0.81, recall: 0.80, f1: 0.80 },
  { method: "keyword_baseline", accuracy: 0.65, precision: 0.62, recall: 0.60, f1: 0.60 },
];

export function ComparePage() {
  const [rows, setRows] = useState<Row[]>(demoRows);

  useEffect(() => {
    // Wire real fetch to backend evaluation endpoint if exposed
    setRows(demoRows);
  }, []);

  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-2xl font-semibold">Graph vs Keyword Baseline</h1>
        <p className="text-sm text-slate-600">Accuracy, precision, recall, F1 with confusion matrix (placeholder data).</p>
      </div>
      <div className="overflow-hidden rounded-lg border bg-white shadow-sm">
        <table className="min-w-full text-sm">
          <thead className="bg-slate-100 text-left">
            <tr>
              <th className="px-4 py-2">Method</th>
              <th className="px-4 py-2">Accuracy</th>
              <th className="px-4 py-2">Precision</th>
              <th className="px-4 py-2">Recall</th>
              <th className="px-4 py-2">F1</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.method} className="border-t">
                <td className="px-4 py-2 font-semibold">{r.method}</td>
                <td className="px-4 py-2">{r.accuracy.toFixed(2)}</td>
                <td className="px-4 py-2">{r.precision.toFixed(2)}</td>
                <td className="px-4 py-2">{r.recall.toFixed(2)}</td>
                <td className="px-4 py-2">{r.f1.toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="rounded-lg border bg-slate-50 p-4 text-sm text-slate-600">
        Confusion matrix visualization can be added with a small SVG/PNG from backend results (`results/figures/confusion_matrix.png`).
      </div>
    </div>
  );
}

