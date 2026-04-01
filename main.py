from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from datetime import datetime

from schemas import CandidateCreate, CandidateResponse, UpdateStatus
from database import candidates_db, generate_id

app = FastAPI(
    title="Candidate Management API",
    description="API for managing recruitment candidates with analytics",
    version="1.0"
)

# ==============================
# 1. CREATE CANDIDATE
# ==============================
@app.post("/candidates", response_model=CandidateResponse)
def create_candidate(candidate: CandidateCreate):
    
    # prevent duplicate email
    if any(c["email"] == candidate.email for c in candidates_db):
        raise HTTPException(status_code=400, detail="Email already exists")

    new_candidate = candidate.dict()
    new_candidate["id"] = generate_id()
    new_candidate["created_at"] = datetime.utcnow()

    candidates_db.append(new_candidate)
    return new_candidate


# ==============================
# 2. GET ALL CANDIDATES
# ==============================
@app.get("/candidates", response_model=List[CandidateResponse])
def get_candidates(status: Optional[str] = Query(None)):
    
    if status:
        return [c for c in candidates_db if c["status"] == status]

    return candidates_db


# ==============================
# 3. UPDATE STATUS
# ==============================
@app.put("/candidates/{candidate_id}/status")
def update_status(candidate_id: str, update: UpdateStatus):

    for candidate in candidates_db:
        if candidate["id"] == candidate_id:
            candidate["status"] = update.status
            return {"message": "Status updated successfully"}

    raise HTTPException(status_code=404, detail="Candidate not found")


# ==============================
# 🌟 4. ANALYTICS (SPECIAL FEATURE)
# ==============================
@app.get("/candidates/analytics")
def get_analytics():

    total = len(candidates_db)

    # count by status
    status_count = {}
    for c in candidates_db:
        status_count[c["status"]] = status_count.get(c["status"], 0) + 1

    # ranking logic
    def score(candidate):
        base = {
            "applied": 1,
            "interview": 2,
            "selected": 3,
            "rejected": 0
        }[candidate["status"]]

        skill_bonus = 1 if "python" in candidate["skill"].lower() else 0
        return base + skill_bonus

    ranked = sorted(candidates_db, key=score, reverse=True)

    return {
        "total_candidates": total,
        "status_distribution": status_count,
        "top_candidates": ranked[:5]
    }