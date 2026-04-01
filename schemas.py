from pydantic import BaseModel, EmailStr
from typing import Literal

# allowed status values
StatusType = Literal["applied", "interview", "selected", "rejected"]

# request body for creating candidate
class CandidateCreate(BaseModel):
    name: str
    email: EmailStr
    skill: str
    status: StatusType

# response model
class CandidateResponse(CandidateCreate):
    id: str

# request for updating status
class UpdateStatus(BaseModel):
    status: StatusType