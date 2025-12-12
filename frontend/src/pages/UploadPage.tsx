import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { UploadArea } from "../components/UploadArea";
import { uploadResume } from "../lib/api";

export function UploadPage() {
  const navigate = useNavigate();
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");

  const handleFiles = async (files: FileList) => {
    setError("");
    setUploading(true);
    try {
      const res = await uploadResume(files[0]);
      navigate(`/profile/${res.resume_id}`);
    } catch (e: any) {
      setError(e.message || "Upload failed");
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-900">Upload Resume</h1>
        <p className="text-sm text-slate-600">End-to-end pipeline: parse, map to Universal Skill Graph, compute metrics, and classify shape.</p>
      </div>
      <UploadArea onFiles={handleFiles} uploading={uploading} />
      {error && <div className="rounded border border-red-200 bg-red-50 p-3 text-sm text-red-700">{error}</div>}
      <div className="rounded-lg border bg-white p-4 text-sm text-slate-600 shadow-sm">
        <strong>Demo tip:</strong> use the synthetic resumes in `data/sample_resumes` to reproduce results.
      </div>
    </div>
  );
}

