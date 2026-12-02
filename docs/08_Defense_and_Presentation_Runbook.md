# Step 08: Defense & Presentation Guide Runbook
**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Document:** Chapter 8 — Defense Runbook, Panel Q&A, and Presentation Script  

---

### 8.1 Verbal Presentation Script (3-Minute Walkthrough)
> *"Good day, Panel. The SITM persistence layer is designed to solve the systemic challenges of the Nigerian SIWES program. Rather than storing records casually, our database comprises 21 normalized tables in 3NF and BCNF.*  
>  
> *Our design is structured into 6 logical clusters:*
> 1. *Central Identity & RBAC (`users`, `roles`, `permissions`) guaranteeing that students, employers, and coordinators access only authorized endpoints.*
> 2. *Academic Structure (`institutions`, `departments`) enforcing that students are registered in accredited universities.*
> 3. *Competency & Opportunity Matrix (`skills`, `student_skills`, `opportunities`, `opportunity_skills`) using Many-to-Many bridge tables to eliminate multivalued skill lists.*
> 4. *Explainable Matching Engine (`match_recommendations`) storing skill similarity scores and geospatial distance computed via the Haversine formula.*
> 5. *Contractual Placements & Dual Supervision (`applications`, `placements`, `logbook_entries`, `supervision_evaluations`) where weekly logbooks require both industry and academic sign-offs.*
> 6. *Compliance Audit Trail (`audit_logs`) capturing before-and-after JSON snapshots of all critical mutations.*

---

### 8.2 Defense Q&A: Model Answers for Examiners

#### Question 1: Why did your group select a relational database model (MySQL/PostgreSQL) instead of a NoSQL document store like MongoDB?
**Model Answer:**  
Model Answer: Our choice was dictated by the strict integrity requirements of the SIWES workflow. Industrial training placements represent formal tripartite contracts between universities, host organisations, and students. A relational model guarantees ACID compliance, strict foreign key constraints, and transactional consistency when ratifying placements and updating available slots. In contrast, NoSQL lacks multi-table join integrity and requires manual application-level referential checks, creating high risks of orphaned applications or oversold placement quotas.

---

#### Question 2: How can you mathematically prove that your database satisfies Third Normal Form (3NF)?
**Model Answer:**  
Model Answer: 3NF requires that the relation is in 2NF and contains no transitive dependencies (X -> Y and Y -> Z where Z is a non-prime attribute). In our design, every table represents a single semantic concept where all non-key attributes depend solely on the key, the whole key, and nothing but the key. For example, in the students table, we do not store university or department names; we store only 'institution_id' and 'department_id'. If we stored 'department_name' in 'students', changing a department name would create update anomalies. By decomposing it into 'departments', all non-key attributes depend directly and non-transitively on their table's primary key.

---

#### Question 3: How does your system enforce Access Control (RBAC) and prevent privilege escalation?
**Model Answer:**  
Model Answer: We implemented an enterprise Many-to-Many RBAC architecture across six tables: users, roles, permissions, user_roles, role_permissions, and user_sessions. Users are assigned roles, and roles possess explicit, granular permission codes (e.g., 'placement:approve', 'opportunity:create'). API endpoints verify permissions via cryptographic JSON Web Tokens (JWT) mapped against the active user session. Furthermore, database-level foreign key constraints (such as 'coordinator_id' in placements referencing 'users.id') enforce that only authorized actor accounts can be bound to supervisory and approval records.

---

#### Question 4: What is the purpose of the Audit Trail, and how does it prevent malicious tampering?
**Model Answer:**  
Model Answer: Academic systems are susceptible to fraudulent placement claims and unverified grade alterations. Our 'audit_logs' table captures every critical event with the actor ID, action code, target table name, target record ID, IP address, user agent, and a UTC microsecond timestamp. Critically, we store 'old_values' and 'new_values' as structured JSON snapshots before and after every modification. This ensures non-repudiation and enables forensic reconstruction of any unauthorized modification.

---

#### Question 5: How does the database support the Explainable Matching Engine and solve the skill-gap problem?
**Model Answer:**  
Model Answer: Rather than treating matching as a black box, the database explicitly persists the components in 'match_recommendations': 'skill_score', 'location_score', 'distance_km', and 'total_match_score'. Additionally, the 'skill_gap_details' column stores a structured JSON breakdown of the candidate's acquired skills versus the employer's required skills that the student lacks, accompanied by plain-text explanation strings in 'explanation_text'. This enables the student portal to show exactly why a recommendation was made and what competencies the student needs to learn.

---

#### Question 6: How does the system resolve distance calculations for location-aware placement?
**Model Answer:**  
Model Answer: Both 'students', 'employers', and 'opportunities' store high-precision geographical coordinates: 'latitude' and 'longitude' using NUMERIC(10, 7) precision (accurate to approximately 11 millimeters). The backend application computes the great-circle spatial distance using the Haversine formula directly from these coordinates. The computed distance in kilometers is stored in 'match_recommendations.distance_km' and normalized into a location score from 0% to 100%, allowing students to discover verified opportunities close to their residence.

---

