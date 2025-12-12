import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { GraphView } from "../components/GraphView";
import { MetricCard } from "../components/MetricCard";
import { SkillBadge } from "../components/SkillBadge";
import { fetchProfile } from "../lib/api";

export function ProfilePage() {
  const { resumeId } = useParams();
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [profile, setProfile] = useState<any>(null);

  useEffect(() => {
    async function load() {
      try {
        const res = await fetchProfile(resumeId || "");
        setProfile(res);
      } catch (e: any) {
        setError(e.message || "Failed to load profile");
      } finally {
        setLoading(false);
      }
    }
    load();
  }, [resumeId]);

  if (loading) return <p>Loading profile...</p>;
  if (error) return <p className="text-red-700">{error}</p>;
  if (!profile) return null;

  const metrics = profile.metrics || {};

  return (
    <div className="flex flex-col gap-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold">Candidate Profile</h1>
          <p className="text-sm text-slate-600">Resume ID: {resumeId}</p>
        </div>
        <span className="rounded-full bg-green-100 px-4 py-2 text-sm font-semibold text-green-700">Shape: {profile.shape_label}</span>
      </div>

      <section className="rounded-lg border bg-white p-4 shadow-sm">
        <h2 className="mb-2 text-lg font-semibold text-slate-900">Canonical Skills</h2>
        <div className="flex flex-wrap gap-2">
          {profile.canonical_skills.map((s: string) => (
            <SkillBadge key={s} skill={s} />
          ))}
        </div>
      </section>

      <section className="grid grid-cols-2 gap-4 md:grid-cols-4">
        <MetricCard label="Avg Degree" value={(metrics.avg_degree ?? 0).toFixed(2)} />
        <MetricCard label="Max Degree" value={(metrics.max_degree ?? 0).toFixed(2)} />
        <MetricCard label="Breadth Entropy" value={(metrics.breadth_entropy ?? 0).toFixed(2)} />
        <MetricCard label="Max Centrality" value={(metrics.max_centrality ?? 0).toFixed(2)} />
      </section>

      <section className="rounded-lg border bg-white p-4 shadow-sm">
        <h2 className="mb-2 text-lg font-semibold text-slate-900">Evidence</h2>
        <div className="space-y-3 text-sm text-slate-700">
          {profile.evidence.slice(0, 9).map((e: any, idx: number) => (
            <div key={idx} className="rounded border bg-slate-50 p-3">
              <div className="font-semibold text-indigo-700">{e.skill}</div>
              <div>{e.snippet}</div>
            </div>
          ))}
        </div>
      </section>

      <section>
        <h2 className="mb-2 text-lg font-semibold text-slate-900">Graph</h2>
        <GraphView graph={profile.graph_json} />
      </section>
    </div>
  );
}

