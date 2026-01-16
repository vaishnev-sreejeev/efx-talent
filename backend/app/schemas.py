from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserLogin(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# --- Event Schemas ---
class EventBase(BaseModel):
    title: str
    description: Optional[str] = None
    type: str
    start_time: datetime
    end_time: datetime
    participant_limit: Optional[int] = None

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: int
    is_active: bool
    
    class Config:
        from_attributes = True

# --- Problem Schemas ---
class ProblemBase(BaseModel):
    title: str
    description: str
    input_format: Optional[str] = None
    output_format: Optional[str] = None
    constraints: Optional[str] = None
    sample_cases: Optional[dict] = None
    score_points: int

class ProblemCreate(ProblemBase):
    test_cases: Optional[dict] = None # Hidden test cases

class ProblemResponse(ProblemBase):
    id: int
    event_id: int

    class Config:
        from_attributes = True