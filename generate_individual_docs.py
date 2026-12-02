import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

DOCS_DIR = os.path.join(os.path.dirname(__file__), "docs")
DOCX_DIR = os.path.join(DOCS_DIR, "docx")
os.makedirs(DOCS_DIR, exist_ok=True)
os.makedirs(DOCX_DIR, exist_ok=True)

# ----------------- STYLING HELPERS -----------------
def set_cell_background(cell, hex_color):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hex_color}"/>')
    tcPr.append(shd)

def add_header_banner(doc, title_text, subtitle_text):
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_inst = p_inst.add_run("NILE UNIVERSITY OF NIGERIA\nDEPARTMENT OF COMPUTER SCIENCE | GROUP 20")
    r_inst.font.size = Pt(10)
    r_inst.font.bold = True
    r_inst.font.color.rgb = RGBColor(26, 54, 93)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run(title_text)
    r_title.font.size = Pt(16)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(43, 108, 176)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run(subtitle_text)
    r_sub.font.size = Pt(10)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(74, 85, 104)

def add_styled_heading(doc, text, level):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.keep_with_next = True
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    run = h.runs[0]
    if level == 1:
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(26, 54, 93)
    elif level == 2:
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(43, 108, 176)
    elif level == 3:
        run.font.size = Pt(10.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(45, 55, 72)
    return h

# ----------------- DATA STRUCTURES (10 MODELS / 10 TABLES) -----------------
group_members = [
    ("Group Leader", "Chibuike IROAGANACHI", "241030205"),
    ("Member 2", "Ibrahim Dantata SAMBO", "241030137"),
    ("Member 3", "Frank Kator NONGO", "241030066"),
    ("Member 4", "Awwal Ummi Kursum HARUNA", "241030077"),
    ("Member 5", "Joshua Mololuwa AKANBI", "241030037"),
    ("Member 6", "Isah Kagara MUSTAPHA", "211103103")
]

models_mapping = [
    ("1", "app/model/user.py", "User", "users", "Central authentication and identity repository across all system roles"),
    ("2", "app/model/role.py", "Role", "roles", "Authorization roles catalog with embedded permission capabilities"),
    ("3", "app/model/user_role.py", "user_roles", "user_roles", "Many-to-Many RBAC bridge connecting users to security roles"),
    ("4", "app/model/academic.py", "Institution", "institutions", "Accredited tertiary institutions and departments offered"),
    ("5", "app/model/student.py", "Student", "students", "Undergraduate profile capturing SIWES eligibility, skills, and GPS coordinates"),
    ("6", "app/model/employer.py", "Employer", "employers", "Verified host organisation profile and internship opportunity postings"),
    ("7", "app/model/matching.py", "MatchRecommendation", "match_recommendations", "Explainable algorithmic match outputs, proximity, and skill gap scores"),
    ("8", "app/model/placement.py", "Placement", "placements", "Unified placement contract, application status, e-logbook, and dual-supervision"),
    ("9", "app/model/audit.py", "AuditLog", "audit_logs", "Immutable security and data mutation audit trail with JSON snapshots"),
    ("10", "app/model/notification.py", "Notification", "notifications", "Asynchronous alert queue for match discoveries, statuses, and reminders")
]

rel_data = [
    ("users", "user_roles", "1 : N", "user_roles.user_id", "CASCADE", "Maps authenticated user to security roles"),
    ("roles", "user_roles", "1 : N", "user_roles.role_id", "CASCADE", "Maps role definitions to assigned users"),
    ("users", "students", "1 : 1", "students.user_id", "CASCADE", "1-to-1 profile specialization for undergraduate students"),
    ("institutions", "students", "1 : N", "students.institution_id", "RESTRICT", "Enforces student enrollment in an accredited institution"),
    ("users", "employers", "1 : 1", "employers.user_id", "CASCADE", "1-to-1 profile specialization for host organisations"),
    ("users", "employers", "1 : N", "employers.verified_by_user_id", "SET NULL", "Records coordinator who validated corporate CAC legitimacy"),
    ("students", "match_recommendations", "1 : N", "match_recommendations.student_id", "CASCADE", "Stores algorithmic recommendation rankings for student"),
    ("employers", "match_recommendations", "1 : N", "match_recommendations.employer_id", "CASCADE", "Links employer opportunity to recommended candidates"),
    ("students", "placements", "1 : N", "placements.student_id", "RESTRICT", "Binds student to ratified placement contract"),
    ("employers", "placements", "1 : N", "placements.employer_id", "RESTRICT", "Binds host employer to ratified placement contract"),
    ("users", "placements", "1 : N", "placements.coordinator_id", "RESTRICT", "Institutional coordinator formally approving placement contract"),
    ("users", "placements", "1 : N", "placements.academic_supervisor_id", "SET NULL", "Assigned faculty academic supervisor"),
    ("users", "placements", "1 : N", "placements.industry_supervisor_id", "SET NULL", "Assigned workplace mentor"),
    ("users", "audit_logs", "1 : N", "audit_logs.user_id", "SET NULL", "Records event initiator identity for audit trail compliance"),
    ("users", "notifications", "1 : N", "notifications.user_id", "CASCADE", "Delivers automated alerts and notifications to user inbox")
]

data_dict = [
    {
        "table": "1. users (app/model/user.py)",
        "desc": "Central authentication and identity entity across all system roles.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Unique user surrogate identifier"),
            ("email", "VARCHAR(100)", "No", "UK, Index", "None", "Official unique email address (login credential)"),
            ("password_hash", "VARCHAR(255)", "No", "None", "None", "Cryptographic Argon2/Bcrypt password hash"),
            ("first_name", "VARCHAR(50)", "No", "None", "None", "Legal first name"),
            ("last_name", "VARCHAR(50)", "No", "None", "None", "Legal surname"),
            ("phone_number", "VARCHAR(20)", "Yes", "None", "None", "Contact phone number for SMS notifications"),
            ("is_active", "BOOLEAN", "No", "None", "TRUE", "Account active status flag"),
            ("is_verified", "BOOLEAN", "No", "None", "FALSE", "Email verification flag"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Account registration timestamp"),
            ("updated_at", "DATETIME", "No", "None", "UTC Now", "Last record modification timestamp")
        ]
    },
    {
        "table": "2. roles (app/model/role.py)",
        "desc": "System authorization levels with embedded permissions summary.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Unique role surrogate identifier"),
            ("name", "VARCHAR(50)", "No", "UK, Index", "None", "Role name (STUDENT, EMPLOYER, COORDINATOR, SUPERVISOR, ADMIN)"),
            ("description", "VARCHAR(255)", "Yes", "None", "None", "Role responsibilities description"),
            ("permissions_summary", "TEXT", "Yes", "None", "None", "Comma-separated or JSON list of permission codes"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Role registration timestamp")
        ]
    },
    {
        "table": "3. user_roles (app/model/user_role.py)",
        "desc": "Many-to-Many bridge table binding users to security roles.",
        "cols": [
            ("user_id", "INT", "No", "PK, FK -> users.id", "None", "Foreign key with CASCADE delete"),
            ("role_id", "INT", "No", "PK, FK -> roles.id", "None", "Foreign key with CASCADE delete"),
            ("assigned_at", "DATETIME", "No", "None", "UTC Now", "Role granting timestamp")
        ]
    },
    {
        "table": "4. institutions (app/model/academic.py)",
        "desc": "Accredited Nigerian tertiary educational institutions and SIWES courses.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Institution identifier"),
            ("name", "VARCHAR(150)", "No", "UK, Index", "None", "Full university/polytechnic legal name"),
            ("code", "VARCHAR(20)", "No", "UK, Index", "None", "Institution abbreviation (e.g. 'NUN')"),
            ("state", "VARCHAR(50)", "No", "None", "None", "Geographical state of main campus"),
            ("city", "VARCHAR(50)", "No", "None", "None", "City location of campus"),
            ("departments_offered", "TEXT", "Yes", "None", "None", "Departments offering SIWES degree programs"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Registration timestamp")
        ]
    },
    {
        "table": "5. students (app/model/student.py)",
        "desc": "Undergraduate student profiles capturing SIWES eligibility, skills, and GPS coordinates.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Student surrogate identifier"),
            ("user_id", "INT", "No", "UK, FK -> users.id", "None", "1-to-1 linkage to user account"),
            ("matric_number", "VARCHAR(30)", "No", "UK, Index", "None", "Institutional matriculation number"),
            ("institution_id", "INT", "No", "FK -> institutions.id", "None", "Enrolled tertiary institution"),
            ("department_name", "VARCHAR(100)", "No", "None", "None", "Academic department (e.g., 'Computer Science')"),
            ("current_level", "INT", "No", "None", "None", "Academic study level (300, 400)"),
            ("cgpa", "NUMERIC(3,2)", "Yes", "None", "None", "Cumulative Grade Point Average (e.g., 4.75)"),
            ("skills", "TEXT", "Yes", "None", "None", "Comma-separated or JSON list of candidate skills"),
            ("proficiency_summary", "TEXT", "Yes", "None", "None", "Summary of proficiencies and experience"),
            ("preferred_location", "VARCHAR(100)", "Yes", "None", "None", "Preferred city or state for training"),
            ("latitude", "NUMERIC(10,7)", "Yes", "None", "None", "GPS Latitude for distance matching"),
            ("longitude", "NUMERIC(10,7)", "Yes", "None", "None", "GPS Longitude for distance matching"),
            ("cv_file_url", "VARCHAR(255)", "Yes", "None", "None", "URL path to student CV document"),
            ("availability_start", "DATE", "No", "None", "None", "Earliest commencement date"),
            ("availability_end", "DATE", "No", "None", "None", "Latest completion date"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Creation timestamp"),
            ("updated_at", "DATETIME", "No", "None", "UTC Now", "Modification timestamp")
        ]
    },
    {
        "table": "6. employers (app/model/employer.py)",
        "desc": "Verified host organisation profile and internship opportunity posting.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Employer entity identifier"),
            ("user_id", "INT", "No", "UK, FK -> users.id", "None", "1-to-1 linkage to user account"),
            ("company_name", "VARCHAR(150)", "No", "Index", "None", "Registered business trading name"),
            ("rc_number", "VARCHAR(50)", "Yes", "UK, Index", "None", "Corporate Affairs Commission (CAC) registration"),
            ("industry_sector", "VARCHAR(80)", "No", "Index", "None", "Sector (e.g. 'Fintech', 'Telecommunications')"),
            ("address", "VARCHAR(255)", "No", "None", "None", "Physical office address"),
            ("city", "VARCHAR(50)", "No", "None", "None", "Office city"),
            ("state", "VARCHAR(50)", "No", "None", "None", "Office state"),
            ("latitude", "NUMERIC(10,7)", "No", "None", "None", "Office GPS Latitude"),
            ("longitude", "NUMERIC(10,7)", "No", "None", "None", "Office GPS Longitude"),
            ("website", "VARCHAR(150)", "Yes", "None", "None", "Corporate website URL"),
            ("contact_phone", "VARCHAR(25)", "No", "None", "None", "Official company contact number"),
            ("opportunity_title", "VARCHAR(120)", "Yes", "Index", "None", "Active internship opening title"),
            ("opportunity_description", "TEXT", "Yes", "None", "None", "Role description and responsibilities"),
            ("required_skills", "TEXT", "Yes", "None", "None", "Required skills and competencies"),
            ("slots_available", "INT", "No", "None", "1", "Placement quota available"),
            ("stipend_amount", "NUMERIC(10,2)", "No", "None", "0.00", "Monthly remuneration in NGN"),
            ("work_mode", "VARCHAR(20)", "No", "None", "'ONSITE'", "'ONSITE', 'REMOTE', 'HYBRID'"),
            ("duration_weeks", "INT", "No", "None", "24", "Standard SIWES duration (weeks)"),
            ("verification_status", "VARCHAR(20)", "No", "Index", "'PENDING'", "'PENDING', 'VERIFIED', 'REJECTED'"),
            ("verified_at", "DATETIME", "Yes", "None", "None", "Verification timestamp"),
            ("verified_by_user_id", "INT", "Yes", "FK -> users.id", "None", "Coordinator/Admin who verified company"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Registration timestamp"),
            ("updated_at", "DATETIME", "No", "None", "UTC Now", "Modification timestamp")
        ]
    },
    {
        "table": "7. match_recommendations (app/model/matching.py)",
        "desc": "Explainable Matching Engine output records storing transparent scores and proximity.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Recommendation record identifier"),
            ("student_id", "INT", "No", "FK -> students.id", "None", "Candidate student ID"),
            ("employer_id", "INT", "No", "FK -> employers.id", "None", "Target host employer ID"),
            ("total_match_score", "NUMERIC(5,2)", "No", "None", "None", "Weighted aggregate match score (%)"),
            ("skill_score", "NUMERIC(5,2)", "No", "None", "None", "Skill similarity component (0 - 100%)"),
            ("location_score", "NUMERIC(5,2)", "No", "None", "None", "Proximity score component (0 - 100%)"),
            ("distance_km", "NUMERIC(8,2)", "No", "None", "None", "Computed spatial distance in kilometers"),
            ("skill_gap_details", "TEXT", "No", "None", "None", "JSON breakdown: acquired vs missing skills"),
            ("explanation_text", "TEXT", "No", "None", "None", "Plain-English 'Why matched' rationale"),
            ("computed_at", "DATETIME", "No", "Index", "UTC Now", "Calculation timestamp")
        ]
    },
    {
        "table": "8. placements (app/model/placement.py)",
        "desc": "Unified placement contract, application status, e-logbook, and dual-supervision.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Placement contract identifier"),
            ("student_id", "INT", "No", "FK -> students.id", "None", "Placed undergraduate"),
            ("employer_id", "INT", "No", "FK -> employers.id", "None", "Host organisation"),
            ("coordinator_id", "INT", "No", "FK -> users.id", "None", "Institutional coordinator approving contract"),
            ("academic_supervisor_id", "INT", "Yes", "FK -> users.id", "None", "Assigned faculty academic supervisor"),
            ("industry_supervisor_id", "INT", "Yes", "FK -> users.id", "None", "Assigned workplace supervisor"),
            ("application_status", "VARCHAR(30)", "No", "Index", "'APPLIED'", "'APPLIED', 'ACCEPTED', 'REJECTED'"),
            ("start_date", "DATE", "No", "None", "None", "Official placement start date"),
            ("end_date", "DATE", "No", "None", "None", "Official placement completion date"),
            ("coordinator_approval_status", "VARCHAR(20)", "No", "Index", "'PENDING'", "'PENDING', 'APPROVED', 'REJECTED'"),
            ("placement_status", "VARCHAR(20)", "No", "Index", "'PENDING'", "'PENDING', 'ACTIVE', 'COMPLETED'"),
            ("logbook_summary", "TEXT", "Yes", "None", "None", "Summary of completed tasks and competencies"),
            ("industry_supervisor_feedback", "TEXT", "Yes", "None", "None", "Workplace mentor weekly review"),
            ("academic_supervisor_comment", "TEXT", "Yes", "None", "None", "Faculty lecturer review and remarks"),
            ("evaluation_score", "INT", "Yes", "None", "None", "Quantitative inspection evaluation grade (1 - 100)"),
            ("supervisor_remarks", "TEXT", "Yes", "None", "None", "Final supervisory assessment remarks"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Creation timestamp"),
            ("updated_at", "DATETIME", "No", "None", "UTC Now", "Modification timestamp")
        ]
    },
    {
        "table": "9. audit_logs (app/model/audit.py)",
        "desc": "Immutable security and operational event log for audit compliance.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Log entry unique identifier"),
            ("user_id", "INT", "Yes", "FK -> users.id", "None", "Initiator ID (NULL for system events)"),
            ("action", "VARCHAR(50)", "No", "Index", "None", "Action code (e.g., 'APPROVE_PLACEMENT')"),
            ("entity_name", "VARCHAR(50)", "No", "Index", "None", "Target database table mutated"),
            ("entity_id", "VARCHAR(50)", "Yes", "Index", "None", "Primary key value of mutated record"),
            ("old_values", "TEXT", "Yes", "None", "None", "JSON payload before mutation"),
            ("new_values", "TEXT", "Yes", "None", "None", "JSON payload after mutation"),
            ("ip_address", "VARCHAR(45)", "Yes", "None", "None", "Client IPv4/IPv6 address"),
            ("user_agent", "VARCHAR(255)", "Yes", "None", "None", "Client browser/device user agent"),
            ("timestamp", "DATETIME", "No", "Index", "UTC Now", "Precise event occurrence timestamp")
        ]
    },
    {
        "table": "10. notifications (app/model/notification.py)",
        "desc": "Asynchronous alerts and communication queue for students, employers, and coordinators.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Notification record identifier"),
            ("user_id", "INT", "No", "FK -> users.id", "None", "Recipient user account"),
            ("title", "VARCHAR(100)", "No", "None", "None", "Notification summary title"),
            ("message", "TEXT", "No", "None", "None", "Full body alert message"),
            ("notification_type", "VARCHAR(30)", "No", "Index", "'SYSTEM'", "'MATCH_ALERT', 'APPLICATION_STATUS', 'APPROVAL_REQUIRED'"),
            ("is_read", "BOOLEAN", "No", "Index", "FALSE", "Read status flag"),
            ("created_at", "DATETIME", "No", "Index", "UTC Now", "Alert generation timestamp")
        ]
    }
]

qa_pairs = [
    (
        "Question 1: Explain the 1-to-1 relationship between your models and database tables.",
        "Model Answer: In our refactored architecture, each of our 10 Python files in app/model maps cleanly to exactly 1 database table. For example, user.py creates 'users', student.py creates 'students', and placement.py creates 'placements'. This ensures maximum codebase clarity and directly synchronizes the code models with our MySQL database tables."
    ),
    (
        "Question 2: How does the system handle Many-to-Many relationships without cluttering the schema?",
        "Model Answer: We use one dedicated bridge table—'user_roles' defined in user_role.py—which resolves the Many-to-Many relationship between 'users' and 'roles'. Other attributes like skills are stored directly within the student and employer tables as structured text/JSON payloads, keeping the schema streamlined at exactly 10 tables."
    ),
    (
        "Question 3: How does the Placement model handle both applications and supervision?",
        "Model Answer: The 'placements' table is a unified lifecycle entity. When an application is submitted, it tracks 'application_status'. Once accepted and ratified by the coordinator, it transitions to an active placement binding the student, host employer, and both Academic and Industry supervisors, recording logbook summaries and inspection evaluation scores in one place."
    ),
    (
        "Question 4: How does the database support location-aware matching in this 10-table design?",
        "Model Answer: Both 'students' and 'employers' store high-precision coordinates: 'latitude' and 'longitude' using NUMERIC(10, 7) precision. The backend Matching Engine calculates the spatial distance using the Haversine formula and persists the result in 'match_recommendations.distance_km' along with the decomposed match scores and explanation text."
    )
]

print("Generating 10-Model / 10-Table Markdown & DOCX Documentation...")

# ==================== STEP 00: INDEX ====================
md_00 = """# SITM 10-Model / 10-Table Architecture & Documentation (Index)

**Project Name:** Smart Internship / Industrial Training Matcher System (SITM)  
**Institution:** Nile University of Nigeria | Department of Computer Science  
**Academic Group:** B.Sc. Computer Science Undergraduate Project Group 20  
**Architecture Model:** 1 File = 1 Model = 1 MySQL Table (10 Models / 10 Tables)  

---

### Group 20 Members

| Role | Full Name | Matriculation Number |
|---|---|---|
| **Group Leader** | Chibuike IROAGANACHI | 241030205 |
| **Member 2** | Ibrahim Dantata SAMBO | 241030137 |
| **Member 3** | Frank Kator NONGO | 241030066 |
| **Member 4** | Awwal Ummi Kursum HARUNA | 241030077 |
| **Member 5** | Joshua Mololuwa AKANBI | 241030037 |
| **Member 6** | Isah Kagara MUSTAPHA | 211103103 |

---

### The 10 Models $\\leftrightarrow$ 10 MySQL Tables Mapping

| # | Python File | Model Class | MySQL Table | Purpose |
|---|---|---|---|---|
| 1 | `app/model/user.py` | `User` | `users` | User authentication & master identity |
| 2 | `app/model/role.py` | `Role` | `roles` | Security roles & permissions summary |
| 3 | `app/model/user_role.py` | `user_roles` | `user_roles` | M:N Bridge connecting users to roles |
| 4 | `app/model/academic.py` | `Institution` | `institutions` | Tertiary institutions & departments |
| 5 | `app/model/student.py` | `Student` | `students` | Student profile, CGPA, skills & GPS |
| 6 | `app/model/employer.py` | `Employer` | `employers` | Verified company & opportunity postings |
| 7 | `app/model/matching.py` | `MatchRecommendation` | `match_recommendations` | Explainable match scores & proximity |
| 8 | `app/model/placement.py` | `Placement` | `placements` | Placement contract & dual supervision |
| 9 | `app/model/audit.py` | `AuditLog` | `audit_logs` | Immutable audit trail & JSON diffs |
| 10 | `app/model/notification.py` | `Notification` | `notifications` | Alerts & communication queue |

---

### Individual Step Documentation

1. [01_Executive_Overview_and_System_Scope.md](01_Executive_Overview_and_System_Scope.md)  
2. [02_System_Architecture_and_Operational_Data_Flows.md](02_System_Architecture_and_Operational_Data_Flows.md)  
3. [03_Database_Normalization_Methodology_and_Proofs.md](03_Database_Normalization_Methodology_and_Proofs.md)  
4. [04_Role_Based_Access_Control_Architecture.md](04_Role_Based_Access_Control_Architecture.md)  
5. [05_Audit_Trail_and_Compliance_Architecture.md](05_Audit_Trail_and_Compliance_Architecture.md)  
6. [06_EER_Diagram_and_Relationship_Matrix.md](06_EER_Diagram_and_Relationship_Matrix.md)  
7. [07_Comprehensive_Data_Dictionary_21_Tables.md](07_Comprehensive_Data_Dictionary_21_Tables.md)  
8. [08_Defense_and_Presentation_Runbook.md](08_Defense_and_Presentation_Runbook.md)  
"""

with open(os.path.join(DOCS_DIR, "00_Overview_and_Index.md"), "w", encoding="utf-8") as f:
    f.write(md_00)

# ==================== STEP 06: EER MATRIX (10 TABLES) ====================
md_06 = """# Step 06: EER Diagram & Relationship Matrix (10 Tables)

**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Architecture:** 10 Clean Tables (1 Model File = 1 MySQL Table)  

---

### 6.1 Relationship Overview
The database comprises **10 tables** connected by **15 foreign key relationships**:
- **One-to-One (1 : 1):** 2 relationships (`users` $\leftrightarrow$ `students`, `users` $\leftrightarrow$ `employers`).
- **Many-to-Many (M : N):** 1 relationship resolved via bridge table (`user_roles` linking `users` and `roles`).
- **One-to-Many (1 : N):** 12 relationships managing placements, recommendations, and auditing.

---

### 6.2 Table Relationships Matrix

| Parent Table | Child Table | Cardinality | Foreign Key Column | On Delete | Business Impact |
|---|---|:---:|---|:---:|---|
| `users` | `user_roles` | 1 : N | `user_roles.user_id` | CASCADE | Connects user account to assigned role. |
| `roles` | `user_roles` | 1 : N | `user_roles.role_id` | CASCADE | Connects role definition to assigned users. |
| `users` | `students` | 1 : 1 | `students.user_id` | CASCADE | 1-to-1 profile specialization for undergraduate students. |
| `institutions` | `students` | 1 : N | `students.institution_id` | RESTRICT | Ensures student is enrolled in accredited institution. |
| `users` | `employers` | 1 : 1 | `employers.user_id` | CASCADE | 1-to-1 profile specialization for host organisation. |
| `users` | `employers` | 1 : N | `employers.verified_by_user_id` | SET NULL | Records coordinator who verified company. |
| `students` | `match_recommendations` | 1 : N | `match_recommendations.student_id` | CASCADE | Stores AI match scores for student. |
| `employers` | `match_recommendations` | 1 : N | `match_recommendations.employer_id` | CASCADE | Links company posting to recommendation results. |
| `students` | `placements` | 1 : N | `placements.student_id` | RESTRICT | Binds student to active placement contract. |
| `employers` | `placements` | 1 : N | `placements.employer_id` | RESTRICT | Binds employer to active placement contract. |
| `users` | `placements` | 1 : N | `placements.coordinator_id` | RESTRICT | Coordinator approving placement contract. |
| `users` | `placements` | 1 : N | `placements.academic_supervisor_id` | SET NULL | Faculty academic supervisor for student. |
| `users` | `placements` | 1 : N | `placements.industry_supervisor_id` | SET NULL | Workplace mentor for student. |
| `users` | `audit_logs` | 1 : N | `audit_logs.user_id` | SET NULL | Records initiator for forensic audit trail. |
| `users` | `notifications` | 1 : N | `notifications.user_id` | CASCADE | Directs alerts to user inbox. |
"""

with open(os.path.join(DOCS_DIR, "06_EER_Diagram_and_Relationship_Matrix.md"), "w", encoding="utf-8") as f:
    f.write(md_06)

doc = Document()
add_header_banner(doc, "STEP 06: EER DIAGRAM & RELATIONSHIP MATRIX", "10 Models / 10 Tables Relationship Matrix")
add_styled_heading(doc, "6. Entity-Relationship Matrix (10 Tables)", level=1)
rel_table = doc.add_table(rows=len(rel_data) + 1, cols=6)
rel_table.alignment = WD_TABLE_ALIGNMENT.CENTER
rel_headers = ["Parent Table", "Child Table", "Cardinality", "Foreign Key", "On Delete", "Business Meaning"]
for i, h in enumerate(rel_headers):
    c = rel_table.cell(0, i)
    c.text = h
    set_cell_background(c, "2B6CB0")
    p = c.paragraphs[0]
    p.runs[0].font.bold = True
    p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
    p.runs[0].font.size = Pt(8.5)

for r_idx, row in enumerate(rel_data, start=1):
    bg = "F7FAFC" if r_idx % 2 == 1 else "FFFFFF"
    for c_idx, text in enumerate(row):
        c = rel_table.cell(r_idx, c_idx)
        c.text = text
        set_cell_background(c, bg)
        p = c.paragraphs[0]
        p.runs[0].font.size = Pt(8)
doc.save(os.path.join(DOCX_DIR, "06_EER_Diagram_and_Relationship_Matrix.docx"))

# ==================== STEP 07: DATA DICTIONARY (10 TABLES) ====================
md_07_lines = [
    "# Step 07: Comprehensive Data Dictionary (10 Tables)\n",
    "**System:** Smart Internship / Industrial Training Matcher System (SITM)  \n",
    "**Architecture:** Exact 10 Tables Specification (1 File = 1 Model = 1 Table)  \n\n",
    "This data dictionary provides field-level physical specifications for all 10 tables in the SITM schema.\n\n---\n"
]

doc = Document()
add_header_banner(doc, "STEP 07: COMPREHENSIVE DATA DICTIONARY", "Field-Level Specifications Across All 10 Tables")
add_styled_heading(doc, "7. Data Dictionary (10 Tables)", level=1)

for item in data_dict:
    md_07_lines.append(f"### {item['table']}\n")
    md_07_lines.append(f"*{item['desc']}*\n\n")
    md_07_lines.append("| Field Name | Physical Type | Null? | Key / Constraints | Default | Functional Description |\n")
    md_07_lines.append("|---|---|:---:|---|---|---|\n")
    for col in item["cols"]:
        md_07_lines.append(f"| `{col[0]}` | `{col[1]}` | {col[2]} | {col[3]} | `{col[4]}` | {col[5]} |\n")
    md_07_lines.append("\n---\n\n")

    # Word Table
    add_styled_heading(doc, item["table"], level=2)
    doc.add_paragraph(item["desc"])
    t = doc.add_table(rows=len(item["cols"]) + 1, cols=6)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Field", "Type", "Null?", "Key / Constraints", "Default", "Description"]
    for i, h in enumerate(headers):
        c = t.cell(0, i)
        c.text = h
        set_cell_background(c, "1A365D")
        p = c.paragraphs[0]
        p.runs[0].font.bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
        p.runs[0].font.size = Pt(8.5)
    for r_idx, row in enumerate(item["cols"], start=1):
        bg = "F7FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            c = t.cell(r_idx, c_idx)
            c.text = str(val)
            set_cell_background(c, bg)
            p = c.paragraphs[0]
            p.runs[0].font.size = Pt(8)
            if c_idx == 0:
                p.runs[0].font.bold = True

with open(os.path.join(DOCS_DIR, "07_Comprehensive_Data_Dictionary_21_Tables.md"), "w", encoding="utf-8") as f:
    f.writelines(md_07_lines)
doc.save(os.path.join(DOCX_DIR, "07_Comprehensive_Data_Dictionary_21_Tables.docx"))

# ==================== STEP 08: DEFENSE RUNBOOK ====================
md_08_lines = [
    "# Step 08: Defense & Presentation Guide Runbook (10 Tables Architecture)\n",
    "**System:** Smart Internship / Industrial Training Matcher System (SITM)  \n\n",
    "---\n\n",
    "### 8.1 Verbal Presentation Script (10 Models / 10 Tables)\n",
    "> *\"Good day, Panel. The SITM database architecture is designed with a direct 1-to-1 mapping: 10 clean Python models generating exactly 10 relational tables in MySQL.*  \n>  \n",
    "> *1. `users`: Central authentication and login account.*  \n",
    "> *2. `roles`: Authorization roles (Student, Employer, Coordinator, Supervisor, Admin).*  \n",
    "> *3. `user_roles`: The Many-to-Many RBAC bridge connecting users to roles.*  \n",
    "> *4. `institutions`: Tertiary educational institutions and SIWES courses.*  \n",
    "> *5. `students`: Undergraduate profile, CGPA, technical skills, and GPS coordinates.*  \n",
    "> *6. `employers`: Verified host company profile and internship opportunity postings.*  \n",
    "> *7. `match_recommendations`: Algorithmic recommendation outputs and Haversine distance.*  \n",
    "> *8. `placements`: Unified placement contract, application status, e-logbook, and dual-supervision.*  \n",
    "> *9. `audit_logs`: Immutable security and data mutation audit trail.*  \n",
    "> *10. `notifications`: Asynchronous alert queue for match discoveries and reminders.\"*\n\n---\n\n",
    "### 8.2 Defense Q&A: Model Answers for Examiners\n\n"
]

doc = Document()
add_header_banner(doc, "STEP 08: DEFENSE & PRESENTATION RUNBOOK", "Oral Examination Preparation and Technical Q&A")
add_styled_heading(doc, "8. Defense & Presentation Guide (10 Tables)", level=1)

for q, a in qa_pairs:
    md_08_lines.append(f"#### {q}\n")
    md_08_lines.append(f"**Model Answer:**  \n{a}\n\n---\n\n")

    qp = doc.add_paragraph()
    qr = qp.add_run(q)
    qr.bold = True
    qr.font.size = Pt(10)
    qr.font.color.rgb = RGBColor(26, 54, 93)

    ap = doc.add_paragraph()
    ar = ap.add_run(a)
    ar.font.size = Pt(9.5)
    ar.font.color.rgb = RGBColor(45, 55, 72)

with open(os.path.join(DOCS_DIR, "08_Defense_and_Presentation_Runbook.md"), "w", encoding="utf-8") as f:
    f.writelines(md_08_lines)
doc.save(os.path.join(DOCX_DIR, "08_Defense_and_Presentation_Runbook.docx"))

print(f"Documentation successfully updated in {DOCS_DIR} and {DOCX_DIR}!")
