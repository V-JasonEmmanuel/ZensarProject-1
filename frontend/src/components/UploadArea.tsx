import { useCallback } from "react";

type Props = {
  onFiles: (files: FileList) => void;
  uploading: boolean;
};

export function UploadArea({ onFiles, uploading }: Props) {
  const handle = useCallback(
    (e: React.DragEvent<HTMLDivElement>) => {
      e.preventDefault();
      if (e.dataTransfer.files?.length) {
        onFiles(e.dataTransfer.files);
      }
    },
    [onFiles],
  );

  return (
    <div
      onDragOver={(e) => e.preventDefault()}
      onDrop={handle}
      className="flex h-48 cursor-pointer items-center justify-center rounded-lg border-2 border-dashed border-slate-300 bg-white text-center shadow-sm"
    >
      <label className="flex h-full w-full cursor-pointer flex-col items-center justify-center gap-2 p-6 text-slate-600">
        <input
          type="file"
          accept=".pdf,.txt"
          className="hidden"
          onChange={(e) => e.target.files && onFiles(e.target.files)}
          disabled={uploading}
        />
        <span className="text-lg font-semibold">{uploading ? "Uploading..." : "Drag & drop resume or click to upload"}</span>
        <span className="text-sm">PDF or TXT. PII is masked in sample data.</span>
      </label>
    </div>
  );
}

