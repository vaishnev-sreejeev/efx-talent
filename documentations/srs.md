# Online Coding Platform

## Overview
Design and implement an **online coding platform** that enables students from around the world to participate in coding events such as contests, assessments, and hackathons.

---

## Functional Requirements

### 1. Coding Event Management
- Create and manage coding events (contests, assessments, hackathons).
- Define:
  - Start and end times  
  - Problem sets  
  - Participant limits  

### 2. User Registration & Tracking
- Allow users to register for events.
- Track:
  - User participation  
  - Progress  
  - Submissions  
  - Results  

### 3. Online Coding Environment
- Provide an in-browser coding interface.
- Support:
  - Real-time code execution  
  - Automatic evaluation of submissions  

### 4. Video Proctoring
- Enable live video monitoring during coding sessions.
- Ensure:
  - Continuous proctoring  
  - Detection of disconnections or anomalies  

---

## Technology Constraints

The system must be designed using the following core technologies:

- **Backend API:** Python (FastAPI)
- **Database:** PostgreSQL (single source of truth)
- **Message Queue:** NATS JetStream (durable work queue)
- **Coordination & Leader Election:** Apache ZooKeeper
- **Orchestration:** Docker / Docker Compose (local setup) or Kubernetes (K8s)
- **Frontend:** React / JavaScript

---

## Design Tasks

### 1. High-Level System Architecture
- Define the overall architecture and major system components.
- Describe interactions between frontend, backend, database, message queue, and auxiliary services.

### 2. Data Flow
Explain the end-to-end data flow for:
- **User Registration**
- **Code Submission and Execution**
- **Video Proctoring Sessions**

### 3. Messaging & Reliability
- Explain how **NATS JetStream**:
  - Ensures message durability  
  - Prevents duplicate execution  
  - Handles retries and acknowledgments  

### 4. Coordination & Leader Election
- Describe how **Apache ZooKeeper** is used for:
  - Leader election  
  - Distributed coordination  
  - Handling failover scenarios  

### 5. Fault Tolerance & Recovery
- Strategies for:
  - Service failure handling  
  - Automatic recovery  
  - Data consistency  

### 6. Horizontal Scalability
- How the system scales:
  - Backend services  
  - Code execution workers  
  - Proctoring services  

### 7. Security Considerations
- Authentication and authorization
- Proctoring integrity (preventing
