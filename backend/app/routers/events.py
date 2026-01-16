from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import database, models, schemas

# This router handles everything starting with "/events"
router = APIRouter(
    prefix="/events",
    tags=["Events"]
)

# --- 1. Create a New Event ---
@router.post("/", response_model=schemas.EventResponse)
def create_event(event: schemas.EventCreate, db: Session = Depends(database.get_db)):
    # Logic: Convert Schema (Pydantic) -> Model (SQLAlchemy)
    db_event = models.Event(**event.model_dump())
    db.add(db_event)
    db.commit()
    db.refresh(db_event) # Get the ID back from the DB
    return db_event

# --- 2. List All Events ---
@router.get("/", response_model=List[schemas.EventResponse])
def read_events(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    events = db.query(models.Event).offset(skip).limit(limit).all()
    return events

# --- 3. Add a Problem to an Event ---
@router.post("/{event_id}/problems", response_model=schemas.ProblemResponse)
def create_problem_for_event(event_id: int, problem: schemas.ProblemCreate, db: Session = Depends(database.get_db)):
    # Logic: Check if event exists first
    db_event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    # Create the problem linked to this event_id
    db_problem = models.Problem(**problem.model_dump(), event_id=event_id)
    db.add(db_problem)
    db.commit()
    db.refresh(db_problem)
    return db_problem

# --- 4. Get Problems for an Event ---
@router.get("/{event_id}/problems", response_model=List[schemas.ProblemResponse])
def read_problems_for_event(event_id: int, db: Session = Depends(database.get_db)):
    problems = db.query(models.Problem).filter(models.Problem.event_id == event_id).all()
    return problems