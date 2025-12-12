import uuid
from pathlib import Path
from typing import Dict

import networkx as nx
from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from . import classify, embeddings, evaluate, extract, graph, ingest
from .config import DATA_DIR, FEEDBACK_JSON
from .schemas import ResumeStatus, SkillEvidence, SkillProfile
from .utils import load_json, save_json

app = FastAPI(title="Universal Skill Graph API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Ensure CORS headers are included even in error responses"""
    from fastapi.exceptions import HTTPException as FastAPIHTTPException
    import traceback
    
    # Don't handle HTTPException - let FastAPI handle it with CORS middleware
    if isinstance(exc, FastAPIHTTPException):
        raise exc
    
    traceback.print_exc()
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal server error: {str(exc)}"},
        headers={
            "Access-Control-Allow-Origin": "http://localhost:5173",
            "Access-Control-Allow-Credentials": "true",
        }
    )

RUN_CACHE: Dict[str, ResumeStatus] = {}
PROFILE_CACHE: Dict[str, SkillProfile] = {}


@app.get("/")
async def root():
    return {"message": "Universal Skill Graph API is running", "status": "ok"}


@app.get("/api/health")
async def health():
    return {"status": "healthy", "version": "0.1.0"}


@app.post("/api/uploadResume")
async def upload_resume(file: UploadFile = File(...)):
    try:
        # Step 1: Save uploaded file
        filename = file.filename or "resume.pdf"
        file_bytes = await file.read()
        if not file_bytes:
            raise HTTPException(status_code=400, detail="Uploaded file is empty")
        
        path = ingest.save_upload(file_bytes, filename)
        resume_id, text = ingest.parse_resume(path)
        
        if not text or len(text.strip()) < 10:
            raise HTTPException(status_code=400, detail="Could not extract text from resume. Please ensure the file is a valid PDF or text file.")
        
        status = ResumeStatus(resume_id=resume_id, status="processing", progress=0.1)
        RUN_CACHE[resume_id] = status

        # Step 2: Extract skills
        try:
            skills, evidence = extract.extract_skills(text)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error extracting skills: {str(e)}")
        
        if not skills:
            raise HTTPException(status_code=400, detail="No skills extracted from resume. Please ensure the resume contains relevant technical skills from the seed list.")
        
        # Step 3: Initialize embedding service (this may download the model on first run)
        try:
            embedder = embeddings.EmbeddingService()
            embedder.load_or_build(skills)
            neighbors = embedder.nearest(skills)
        except Exception as e:
            error_detail = str(e)
            if "model" in error_detail.lower() or "download" in error_detail.lower():
                raise HTTPException(status_code=500, detail=f"Error initializing embeddings: {error_detail}. The model may be downloading (this can take 1-2 minutes on first run), please try again in a moment.")
            raise HTTPException(status_code=500, detail=f"Error computing embeddings: {error_detail}")
        
        # Step 4: Build graph and compute metrics
        try:
            g = graph.build_usg(skills, neighbors)
            graph.persist_usg(g)
            metrics = graph.compute_metrics(g)
            membership = graph.community_spread(g)
            breadth = graph.breadth_entropy(membership)
            peaks = classify.detect_peaks(metrics)
            label = classify.shape_label(metrics, breadth, top_peaks=peaks)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error building skill graph: {str(e)}")

        # Step 5: Create profile
        profile = SkillProfile(
            canonical_skills=skills,
            evidence=[SkillEvidence(skill=k, snippet=v[0] if v else "", score=1.0) for k, v in evidence.items() if k in skills],
            graph_json=graph.export_graph(g),
            metrics={**metrics, "breadth_entropy": breadth},
            shape_label=label,
        )
        PROFILE_CACHE[resume_id] = profile
        RUN_CACHE[resume_id] = ResumeStatus(resume_id=resume_id, status="completed", progress=1.0)

        return {"resume_id": resume_id, "status": RUN_CACHE[resume_id].status}
    except HTTPException:
        # Re-raise HTTPExceptions as-is (they already have proper status codes)
        raise
    except Exception as e:
        import traceback
        error_msg = str(e)
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Unexpected error processing resume: {error_msg}")


@app.get("/api/resume/{resume_id}/status")
async def resume_status(resume_id: str):
    status = RUN_CACHE.get(resume_id)
    if not status:
        raise HTTPException(status_code=404, detail="resume not found")
    return {"status": status.status, "progress": status.progress}


@app.get("/api/resume/{resume_id}/profile")
async def resume_profile(resume_id: str):
    profile = PROFILE_CACHE.get(resume_id)
    if not profile:
        raise HTTPException(status_code=404, detail="profile not found")
    return {
        "canonical_skills": profile.canonical_skills,
        "graph_json": profile.graph_json,
        "metrics": profile.metrics,
        "shape_label": profile.shape_label,
        "evidence": [e.__dict__ for e in profile.evidence],
    }


@app.post("/api/feedback")
async def feedback(payload: Dict):
    resume_id = payload.get("resume_id", uuid.uuid4().hex)
    corrections = payload.get("corrections", {})
    stored = load_json(FEEDBACK_JSON, default={})
    stored[resume_id] = corrections
    save_json(FEEDBACK_JSON, stored)
    return {"status": "accepted", "resume_id": resume_id}

