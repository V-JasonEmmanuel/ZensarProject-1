export type UploadResponse = { resume_id: string; status: string };
export type ResumeProfile = {
  canonical_skills: string[];
  graph_json: any;
  metrics: Record<string, number>;
  shape_label: string;
  evidence: { skill: string; snippet: string; score: number }[];
};

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function uploadResume(file: File): Promise<UploadResponse> {
  const form = new FormData();
  form.append("file", file);
  const res = await fetch(`${API_URL}/api/uploadResume`, { method: "POST", body: form });
  if (!res.ok) {
    let errorMessage = "Upload failed";
    try {
      const errorData = await res.json();
      errorMessage = errorData.detail || errorData.message || errorMessage;
    } catch {
      errorMessage = `Upload failed: ${res.status} ${res.statusText}`;
    }
    throw new Error(errorMessage);
  }
  return res.json();
}

export async function fetchProfile(resumeId: string): Promise<ResumeProfile> {
  const res = await fetch(`${API_URL}/api/resume/${resumeId}/profile`);
  if (!res.ok) {
    let errorMessage = "Profile not found";
    try {
      const errorData = await res.json();
      errorMessage = errorData.detail || errorData.message || errorMessage;
    } catch {
      errorMessage = `Failed to load profile: ${res.status} ${res.statusText}`;
    }
    throw new Error(errorMessage);
  }
  return res.json();
}

export async function fetchStatus(resumeId: string): Promise<{ status: string; progress: number }> {
  const res = await fetch(`${API_URL}/api/resume/${resumeId}/status`);
  if (!res.ok) throw new Error("status not found");
  return res.json();
}

