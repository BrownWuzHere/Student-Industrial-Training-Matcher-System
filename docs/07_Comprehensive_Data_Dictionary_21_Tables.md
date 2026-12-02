# Step 07: Comprehensive Data Dictionary (21 Tables)
**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Document:** Chapter 7 — Complete Physical Field Specifications  

This data dictionary provides field-level physical specifications for all 21 tables in the SITM schema, including data types, nullability, constraints, defaults, and descriptions.

---
### 1. users
*Central identity and authentication repository for all system actors.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Unique user surrogate identifier |
| `email` | `VARCHAR(100)` | No | UK, Index | `None` | Official unique email address (login credential) |
| `password_hash` | `VARCHAR(255)` | No | None | `None` | Cryptographic Argon2/Bcrypt password hash |
| `first_name` | `VARCHAR(50)` | No | None | `None` | Legal first name |
| `last_name` | `VARCHAR(50)` | No | None | `None` | Legal surname |
| `phone_number` | `VARCHAR(20)` | Yes | None | `None` | Contact phone number for SMS notifications |
| `is_active` | `BOOLEAN` | No | None | `TRUE` | Account active status flag |
| `is_verified` | `BOOLEAN` | No | None | `FALSE` | Email ownership verification flag |
| `created_at` | `DATETIME` | No | None | `UTC Now` | Account creation timestamp |
| `updated_at` | `DATETIME` | No | None | `UTC Now` | Last record modification timestamp |

---

### 2. roles
*Role catalog encapsulating system authorization levels.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Unique role surrogate identifier |
| `name` | `VARCHAR(50)` | No | UK, Index | `None` | Distinct role name (STUDENT, EMPLOYER, COORDINATOR, etc.) |
| `description` | `VARCHAR(255)` | Yes | None | `None` | Scope and responsibilities of the role |
| `created_at` | `DATETIME` | No | None | `UTC Now` | Role registration timestamp |

---

### 3. permissions
*Granular operational permission codes for method/route authorization.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Unique permission surrogate identifier |
| `code` | `VARCHAR(80)` | No | UK, Index | `None` | Unique permission string (e.g., 'opportunity:create') |
| `module` | `VARCHAR(50)` | No | None | `None` | Functional module (e.g., 'PLACEMENTS') |
| `description` | `VARCHAR(255)` | Yes | None | `None` | Plain-text operation explanation |
| `created_at` | `DATETIME` | No | None | `UTC Now` | Permission creation timestamp |

---

### 4. user_roles
*Many-to-Many bridge table binding users to roles.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `user_id` | `INT` | No | PK, FK -> users.id | `None` | Foreign key with CASCADE delete |
| `role_id` | `INT` | No | PK, FK -> roles.id | `None` | Foreign key with CASCADE delete |
| `assigned_at` | `DATETIME` | No | None | `UTC Now` | Role granting timestamp |

---

### 5. role_permissions
*Many-to-Many bridge table assigning permissions to roles.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `role_id` | `INT` | No | PK, FK -> roles.id | `None` | Foreign key with CASCADE delete |
| `permission_id` | `INT` | No | PK, FK -> permissions.id | `None` | Foreign key with CASCADE delete |
| `assigned_at` | `DATETIME` | No | None | `UTC Now` | Permission assignment timestamp |

---

### 6. user_sessions
*Active user sessions and refresh token tracking for security.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Session record identifier |
| `user_id` | `INT` | No | FK -> users.id | `None` | Foreign key referencing user |
| `refresh_token_hash` | `VARCHAR(255)` | No | UK, Index | `None` | Secure hash of issued refresh token |
| `ip_address` | `VARCHAR(45)` | Yes | None | `None` | Client IP address at authentication |
| `user_agent` | `VARCHAR(255)` | Yes | None | `None` | Client browser/device user agent |
| `expires_at` | `DATETIME` | No | None | `None` | Token expiration deadline |
| `is_revoked` | `BOOLEAN` | No | None | `FALSE` | Session revocation flag |

---

### 7. audit_logs
*Immutable security and operational event log for audit compliance.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Log entry unique identifier |
| `user_id` | `INT` | Yes | FK -> users.id | `None` | Initiator ID (NULL for system events) |
| `action` | `VARCHAR(50)` | No | Index | `None` | Action code (e.g., 'APPROVE_PLACEMENT') |
| `entity_name` | `VARCHAR(50)` | No | Index | `None` | Target database table mutated |
| `entity_id` | `VARCHAR(50)` | Yes | Index | `None` | Primary key value of mutated record |
| `old_values` | `TEXT` | Yes | None | `None` | JSON payload before mutation |
| `new_values` | `TEXT` | Yes | None | `None` | JSON payload after mutation |
| `ip_address` | `VARCHAR(45)` | Yes | None | `None` | Client IPv4/IPv6 address |
| `timestamp` | `DATETIME` | No | Index | `UTC Now` | Precise event occurrence timestamp |

---

### 8. institutions
*Accredited Nigerian tertiary educational institutions.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Institution identifier |
| `name` | `VARCHAR(150)` | No | UK, Index | `None` | Full university/polytechnic legal name |
| `code` | `VARCHAR(20)` | No | UK, Index | `None` | Institutional abbreviation (e.g. 'NUN') |
| `state` | `VARCHAR(50)` | No | None | `None` | Geographical state of main campus |
| `city` | `VARCHAR(50)` | No | None | `None` | City location of campus |

---

### 9. departments
*Academic departments offering SIWES-qualifying degree courses.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Department identifier |
| `institution_id` | `INT` | No | FK -> institutions.id | `None` | Parent tertiary institution |
| `name` | `VARCHAR(100)` | No | None | `None` | Academic department name (e.g. 'Computer Science') |
| `code` | `VARCHAR(20)` | No | None | `None` | Departmental code (e.g. 'CSC') |

---

### 10. students
*Undergraduate student profiles capturing SIWES eligibility and location coordinates.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Student surrogate identifier |
| `user_id` | `INT` | No | UK, FK -> users.id | `None` | 1-to-1 linkage to user account |
| `matric_number` | `VARCHAR(30)` | No | UK, Index | `None` | Institutional matriculation number |
| `institution_id` | `INT` | No | FK -> institutions.id | `None` | Enrolled institution |
| `department_id` | `INT` | No | FK -> departments.id | `None` | Enrolled department |
| `current_level` | `INT` | No | None | `None` | Academic study level (300, 400) |
| `cgpa` | `NUMERIC(3,2)` | Yes | None | `None` | Cumulative Grade Point Average (e.g. 4.75) |
| `latitude` | `NUMERIC(10,7)` | Yes | None | `None` | GPS Latitude for distance matching |
| `longitude` | `NUMERIC(10,7)` | Yes | None | `None` | GPS Longitude for distance matching |
| `availability_start` | `DATE` | No | None | `None` | Earliest placement commencement date |
| `availability_end` | `DATE` | No | None | `None` | Latest mandatory completion date |

---

### 11. skills
*Standardized competency taxonomy catalog.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Skill taxonomy identifier |
| `name` | `VARCHAR(80)` | No | UK, Index | `None` | Skill title (e.g., 'Python', 'FastAPI', 'Cybersecurity') |
| `category` | `VARCHAR(50)` | No | Index | `None` | Discipline category (e.g., 'Software Development') |
| `description` | `TEXT` | Yes | None | `None` | Scope of technical competency |

---

### 12. student_skills
*Skill Matrix mapping student technical proficiencies.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Bridge record identifier |
| `student_id` | `INT` | No | FK -> students.id | `None` | Candidate student ID (Unique with skill_id) |
| `skill_id` | `INT` | No | FK -> skills.id | `None` | Competency skill ID |
| `proficiency_level` | `VARCHAR(20)` | No | None | `'INTERMEDIATE'` | Level ('BEGINNER', 'INTERMEDIATE', 'ADVANCED') |
| `years_experience` | `NUMERIC(3,1)` | No | None | `1.0` | Practical experience in years |
| `verified_by_coordinator` | `BOOLEAN` | No | None | `FALSE` | Coordinator verified competency flag |

---

### 13. employers
*Host organisation profiles with CAC registration and coordinator verification.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Employer entity identifier |
| `user_id` | `INT` | No | UK, FK -> users.id | `None` | 1-to-1 linkage to user account |
| `company_name` | `VARCHAR(150)` | No | Index | `None` | Registered business trading name |
| `rc_number` | `VARCHAR(50)` | Yes | UK, Index | `None` | Corporate Affairs Commission (CAC) registration |
| `industry_sector` | `VARCHAR(80)` | No | Index | `None` | Sector (e.g. 'Fintech', 'Telecommunications') |
| `latitude` | `NUMERIC(10,7)` | No | None | `None` | Physical office GPS Latitude |
| `longitude` | `NUMERIC(10,7)` | No | None | `None` | Physical office GPS Longitude |
| `verification_status` | `VARCHAR(20)` | No | Index | `'PENDING'` | Status ('PENDING', 'VERIFIED', 'REJECTED') |
| `verified_by_user_id` | `INT` | Yes | FK -> users.id | `None` | Coordinator/Admin who verified employer |

---

### 14. opportunities
*Industrial training / Internship job postings published by verified employers.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Posting identifier |
| `employer_id` | `INT` | No | FK -> employers.id | `None` | Host organisation |
| `title` | `VARCHAR(120)` | No | Index | `None` | Role title (e.g., 'Junior Backend Intern') |
| `description` | `TEXT` | No | None | `None` | Full job role and responsibilities description |
| `slots_available` | `INT` | No | None | `1` | Total student placement quotas |
| `stipend_amount` | `NUMERIC(10,2)` | No | None | `0.00` | Monthly remuneration in NGN |
| `work_mode` | `VARCHAR(20)` | No | None | `'ONSITE'` | 'ONSITE', 'REMOTE', 'HYBRID' |
| `latitude` | `NUMERIC(10,7)` | No | None | `None` | Work location Latitude for distance ranking |
| `longitude` | `NUMERIC(10,7)` | No | None | `None` | Work location Longitude for distance ranking |
| `duration_weeks` | `INT` | No | None | `24` | Standard SIWES duration (weeks) |
| `application_deadline` | `DATE` | No | None | `None` | Application closure cutoff date |
| `status` | `VARCHAR(25)` | No | Index | `'PENDING_APPROVAL'` | 'DRAFT', 'PENDING_APPROVAL', 'ACTIVE', 'FILLED' |

---

### 15. opportunity_skills
*Specific skill requirements and mathematical weights for opportunities.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Bridge identifier |
| `opportunity_id` | `INT` | No | FK -> opportunities.id | `None` | Target opportunity (Unique with skill_id) |
| `skill_id` | `INT` | No | FK -> skills.id | `None` | Required skill |
| `importance_level` | `VARCHAR(20)` | No | None | `'REQUIRED'` | 'REQUIRED' vs 'PREFERRED' |
| `weight` | `NUMERIC(3,2)` | No | None | `1.00` | Weight coefficient in matching formula (0.1 - 1.0) |
| `min_proficiency` | `VARCHAR(20)` | No | None | `'BEGINNER'` | Minimum required proficiency threshold |

---

### 16. match_recommendations
*Explainable Matching Engine output records storing transparent scores and skill gaps.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Recommendation record identifier |
| `student_id` | `INT` | No | FK -> students.id | `None` | Target candidate (Unique with opportunity_id) |
| `opportunity_id` | `INT` | No | FK -> opportunities.id | `None` | Target opportunity |
| `total_match_score` | `NUMERIC(5,2)` | No | None | `None` | Weighted aggregate score (e.g. 88.50%) |
| `skill_score` | `NUMERIC(5,2)` | No | None | `None` | Skill similarity component (0 - 100%) |
| `location_score` | `NUMERIC(5,2)` | No | None | `None` | Geographical proximity component (0 - 100%) |
| `distance_km` | `NUMERIC(8,2)` | No | None | `None` | Computed spatial distance in kilometers |
| `skill_gap_details` | `TEXT` | No | None | `None` | JSON payload detailing acquired vs missing skills |
| `explanation_text` | `TEXT` | No | None | `None` | Plain-English 'Why matched' rationale |

---

### 17. applications
*Candidate formal applications for internship postings.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Application tracking identifier |
| `student_id` | `INT` | No | FK -> students.id | `None` | Applying student (Unique with opportunity_id) |
| `opportunity_id` | `INT` | No | FK -> opportunities.id | `None` | Target placement opportunity |
| `status` | `VARCHAR(30)` | No | Index | `'APPLIED'` | 'APPLIED', 'SHORTLISTED', 'ACCEPTED', 'DECLINED' |
| `applied_at` | `DATETIME` | No | None | `UTC Now` | Application submission timestamp |
| `response_deadline` | `DATETIME` | Yes | None | `None` | Cutoff for employer response before escalation |
| `employer_notes` | `TEXT` | Yes | None | `None` | Employer internal review notes |

---

### 18. placements
*Ratified industrial training placement contracts binding all stakeholders.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Placement contract identifier |
| `application_id` | `INT` | No | UK, FK -> applications.id | `None` | 1-to-1 linkage to accepted application |
| `student_id` | `INT` | No | FK -> students.id | `None` | Placed undergraduate |
| `employer_id` | `INT` | No | FK -> employers.id | `None` | Host organisation |
| `coordinator_id` | `INT` | No | FK -> users.id | `None` | Institutional SIWES coordinator approving contract |
| `academic_supervisor_id` | `INT` | Yes | FK -> users.id | `None` | Assigned faculty academic supervisor |
| `industry_supervisor_id` | `INT` | Yes | FK -> users.id | `None` | Assigned workplace supervisor |
| `start_date` | `DATE` | No | None | `None` | Official placement start date |
| `end_date` | `DATE` | No | None | `None` | Official placement completion date |
| `coordinator_approval_status` | `VARCHAR(20)` | No | Index | `'PENDING'` | 'PENDING', 'APPROVED', 'REJECTED' |
| `placement_status` | `VARCHAR(20)` | No | Index | `'PENDING'` | 'PENDING', 'ACTIVE', 'COMPLETED', 'TERMINATED' |

---

### 19. logbook_entries
*Periodic e-logbook submissions capturing daily tasks, hours, and dual-supervision.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Logbook entry identifier |
| `placement_id` | `INT` | No | FK -> placements.id | `None` | Associated placement contract |
| `week_number` | `INT` | No | None | `None` | SIWES training week sequence (1 to 24) |
| `entry_date` | `DATE` | No | None | `None` | Activity execution date |
| `tasks_performed` | `TEXT` | No | None | `None` | Detailed technical narrative of tasks executed |
| `skills_applied` | `TEXT` | No | None | `None` | Competencies and tools utilized |
| `hours_worked` | `NUMERIC(4,1)` | No | None | `8.0` | Work hours completed |
| `industry_supervisor_status` | `VARCHAR(20)` | No | None | `'PENDING'` | 'PENDING', 'APPROVED', 'NEEDS_REVISION' |
| `academic_supervisor_status` | `VARCHAR(20)` | No | None | `'PENDING'` | 'PENDING', 'ACKNOWLEDGED' |

---

### 20. supervision_evaluations
*Formal physical or virtual inspection reports submitted by faculty supervisors.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Inspection evaluation identifier |
| `placement_id` | `INT` | No | FK -> placements.id | `None` | Associated placement contract |
| `supervisor_id` | `INT` | No | FK -> users.id | `None` | Faculty supervisor conducting visit |
| `visit_type` | `VARCHAR(20)` | No | None | `'PHYSICAL'` | 'PHYSICAL' or 'VIRTUAL' |
| `visit_date` | `DATE` | No | None | `None` | Date of supervisory visit |
| `technical_score` | `INT` | No | None | `None` | Quantitative technical progress score (1 - 100) |
| `attendance_discipline_score` | `INT` | No | None | `None` | Quantitative discipline/punctuality score (1 - 100) |
| `supervisor_remarks` | `TEXT` | Yes | None | `None` | Qualitative evaluation remarks and feedback |

---

### 21. notifications
*Asynchronous alerts and communication queue for students, employers, and coordinators.*

| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |
|---|---|:---:|---|---|---|
| `id` | `INT` | No | PK | `Autoincrement` | Notification record identifier |
| `user_id` | `INT` | No | FK -> users.id | `None` | Recipient user account |
| `title` | `VARCHAR(100)` | No | None | `None` | Notification summary title |
| `message` | `TEXT` | No | None | `None` | Full body alert message |
| `notification_type` | `VARCHAR(30)` | No | Index | `'SYSTEM'` | 'MATCH_ALERT', 'APPLICATION_STATUS', 'APPROVAL_REQUIRED' |
| `is_read` | `BOOLEAN` | No | Index | `FALSE` | Read status flag |
| `created_at` | `DATETIME` | No | Index | `UTC Now` | Alert generation timestamp |

---

