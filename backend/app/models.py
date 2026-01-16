from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Text, JSON, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    registrations = relationship("Registration", back_populates="user")
    submissions = relationship("Submission", back_populates="user")

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    type = Column(String, nullable=False) # CONTEST, ASSESSMENT, HACKATHON
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)
    participant_limit = Column(Integer)
    is_active = Column(Boolean, default=True)

    # Relationships
    registrations = relationship("Registration", back_populates="event")
    problems = relationship("Problem", back_populates="event")

class Registration(Base):
    __tablename__ = "registrations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    event_id = Column(Integer, ForeignKey("events.id"))
    registered_at = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String, default="REGISTERED") # REGISTERED, CHECKED_IN, DISQUALIFIED

    # Relationships
    user = relationship("User", back_populates="registrations")
    event = relationship("Event", back_populates="registrations")
    proctoring_sessions = relationship("ProctoringSession", back_populates="registration")

class Problem(Base):
    __tablename__ = "problems"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, ForeignKey("events.id"))
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    input_format = Column(Text)
    output_format = Column(Text)
    constraints = Column(Text)
    sample_cases = Column(JSON) # Public test cases
    test_cases = Column(JSON)   # Hidden test cases
    score_points = Column(Integer, nullable=False)

    # Relationships
    event = relationship("Event", back_populates="problems")
    submissions = relationship("Submission", back_populates="problem")

class Submission(Base):
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    problem_id = Column(Integer, ForeignKey("problems.id"))
    event_id = Column(Integer, ForeignKey("events.id"))
    code_content = Column(Text, nullable=False)
    language = Column(String, nullable=False)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String, default="PENDING") # PENDING, ACCEPTED, REJECTED, ERROR
    execution_time = Column(Float)
    memory_usage = Column(Float)
    score = Column(Integer, default=0)

    # Relationships
    user = relationship("User", back_populates="submissions")
    problem = relationship("Problem", back_populates="submissions")

class ProctoringSession(Base):
    __tablename__ = "proctoring_sessions"

    id = Column(Integer, primary_key=True, index=True)
    registration_id = Column(Integer, ForeignKey("registrations.id"))
    start_time = Column(DateTime(timezone=True), server_default=func.now())
    end_time = Column(DateTime(timezone=True))
    status = Column(String, default="ACTIVE") # ACTIVE, ENDED, FLAGGED
    anomalies = Column(JSON) # List of detected anomalies

    # Relationships
    registration = relationship("Registration", back_populates="proctoring_sessions")