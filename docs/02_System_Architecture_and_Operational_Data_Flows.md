# Step 02: System Architecture & Operational Data Flows

**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Document:** Chapter 2 — Four-Tier Model & Operational Data Flows  

---

### 2.1 Four-Tier Architectural Model
The SITM platform operates on a robust Four-Tier Architectural Model:
1. **Client Tier:** Web and Mobile interfaces designed for Students, Employers, Coordinators, and Supervisors.
2. **Logic & API Tier:** High-performance RESTful API built with FastAPI and Pydantic validation schemas.
3. **Data & Persistence Tier:** 21-table normalized Relational Database (MySQL/PostgreSQL) with SQLAlchemy ORM and Alembic migrations.
4. **Output & Notification Tier:** Explainable match score outputs, PDF report generation, and asynchronous email/SMS notifications.

---

### 2.2 The 5 Operational Data Flows (F1 to F5)

#### Flow F1: Student Profile & Skill Matrix Creation
- **Actors:** Undergraduate Students
- **Process:** Students authenticate, supply verified academic credentials (institution, department, matriculation number, CGPA), define availability dates, set geographic location preferences (`latitude` and `longitude`), and declare proficiencies across standardized technical competencies.
- **Entities Affected:** `users`, `students`, `student_skills`.

#### Flow F2: Employer Opportunity Posting & Verification
- **Actors:** Host Organisation Representatives & Institutional Coordinators
- **Process:** Companies register using Corporate Affairs Commission (CAC) registration numbers. Institutional coordinators vet company legitimacy. Once verified, employers publish internship postings detailing slot quotas, stipend amounts, work mode (onsite/remote/hybrid), office coordinates, and required skill weights.
- **Entities Affected:** `users`, `employers`, `opportunities`, `opportunity_skills`.

#### Flow F3: Explainable Algorithmic Matching
- **Actors:** Backend Matching Engine
- **Process:** The system computes a multi-factor score for every eligible student-opportunity pair. It combines skill similarity (Jaccard/Cosine index) with physical distance calculated from GPS coordinates via the Haversine formula. The engine outputs a total percentage, distance in kilometers, skill-gap analysis, and human-readable explanation strings.
- **Entities Affected:** `match_recommendations`.

#### Flow F4: Application & Automated Follow-Up
- **Actors:** Students & Employers
- **Process:** Students review recommendation rankings and submit applications. Employers receive notifications, review portfolios, and issue acceptance or rejection decisions within designated response windows. Automated background jobs escalate overdue applications.
- **Entities Affected:** `applications`, `notifications`.

#### Flow F5: Placement Ratification & Dual-Supervision Monitoring
- **Actors:** Coordinators, Students, Industry Supervisors, Academic Supervisors
- **Process:** Upon employer acceptance, the university SIWES Coordinator formally approves the placement contract. An academic supervisor and workplace mentor are assigned. During the internship, the student submits weekly e-logbook entries signed off by both supervisors. Supervisors log quantitative inspection scores during physical and virtual visits.
- **Entities Affected:** `placements`, `logbook_entries`, `supervision_evaluations`.
