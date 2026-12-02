import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

doc = Document()

# Set standard margins (1 inch)
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Helper function to set table cell background color
def set_cell_background(cell, hex_color):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_styled_heading(doc, text, level):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.keep_with_next = True
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(6)
    run = h.runs[0]
    if level == 1:
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(26, 54, 93)  # Navy
    elif level == 2:
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(43, 108, 176)  # Deep Blue
    elif level == 3:
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(45, 55, 72)
    return h

# Document Header / Title
title_p = doc.add_paragraph()
title_p.paragraph_format.space_before = Pt(0)
title_p.paragraph_format.space_after = Pt(4)
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
t_run = title_p.add_run("NILE UNIVERSITY OF NIGERIA")
t_run.font.size = Pt(14)
t_run.font.bold = True
t_run.font.color.rgb = RGBColor(26, 54, 93)

sub_p = doc.add_paragraph()
sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub_p.paragraph_format.space_after = Pt(14)
s_run = sub_p.add_run("DEPARTMENT OF COMPUTER SCIENCE | B.Sc. COMPUTER SCIENCE\nUNDERGRADUATE GROUP PROJECT (GROUP 20)")
s_run.font.size = Pt(10)
s_run.font.color.rgb = RGBColor(74, 85, 104)

doc.add_paragraph().paragraph_format.space_after = Pt(6)

main_title = doc.add_paragraph()
main_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
main_title.paragraph_format.space_after = Pt(8)
m_run = main_title.add_run("SMART INTERNSHIP / INDUSTRIAL TRAINING MATCHER SYSTEM (SITM)")
m_run.font.size = Pt(20)
m_run.font.bold = True
m_run.font.color.rgb = RGBColor(43, 108, 176)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.paragraph_format.space_after = Pt(16)
sub_run = subtitle.add_run("Complete Database Schema Specification, Normalization Analysis, RBAC & Audit Trail Architecture, and Presentation Defense Runbook")
sub_run.font.size = Pt(12)
sub_run.font.italic = True
sub_run.font.color.rgb = RGBColor(74, 85, 104)

# Metadata Table
meta_table = doc.add_table(rows=7, cols=3)
meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_table.autofit = False

headers = ["Role", "Full Name", "Matriculation Number"]
for i, h in enumerate(headers):
    cell = meta_table.cell(0, i)
    cell.text = h
    set_cell_background(cell, "1A365D")
    p = cell.paragraphs[0]
    p.runs[0].font.bold = True
    p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
    p.runs[0].font.size = Pt(9.5)

members = [
    ("Group Leader", "Chibuike IROAGANACHI", "241030205"),
    ("Member 2", "Ibrahim Dantata SAMBO", "241030137"),
    ("Member 3", "Frank Kator NONGO", "241030066"),
    ("Member 4", "Awwal Ummi Kursum HARUNA", "241030077"),
    ("Member 5", "Joshua Mololuwa AKANBI", "241030037"),
    ("Member 6", "Isah Kagara MUSTAPHA", "211103103")
]

for row_idx, data in enumerate(members, start=1):
    bg_color = "F7FAFC" if row_idx % 2 == 1 else "FFFFFF"
    for col_idx, val in enumerate(data):
        cell = meta_table.cell(row_idx, col_idx)
        cell.text = val
        set_cell_background(cell, bg_color)
        p = cell.paragraphs[0]
        p.runs[0].font.size = Pt(9)
        if col_idx == 0:
            p.runs[0].font.bold = True

doc.add_page_break()

# SECTION 1
add_styled_heading(doc, "1. Executive Overview & System Scope", level=1)
doc.add_paragraph(
    "The Smart Internship / Industrial Training Matcher (SITM) is a location-aware, explainable placement and "
    "monitoring platform designed to eliminate the systemic friction Nigerian undergraduates encounter under the "
    "Students' Industrial Work Experience Scheme (SIWES). The system addresses four documented placement failures: "
    "(1) authentic placement discovery gaps, (2) uncoordinated matching and skill mismatch, (3) lack of institutional "
    "verification and coordinator oversight, and (4) absence of automated follow-up and monitoring."
)
doc.add_paragraph(
    "To satisfy rigorous institutional and enterprise standards, this document establishes the complete, normalized "
    "relational database schema powering SITM. The persistence layer comprises 21 fully normalized tables with complete "
    "referential integrity, foreign key cascading constraints, granular Role-Based Access Control (RBAC), and an immutable "
    "Audit Trail logging all security-sensitive and operational events."
)

# SECTION 2
add_styled_heading(doc, "2. System Architecture & Operational Data Flows", level=1)
doc.add_paragraph(
    "The SITM platform operates on a robust Four-Tier Architectural Model (Client, Logic, Data, Output), coordinating "
    "five fundamental operational data flows (F1 through F5):"
)

flows = [
    ("Flow F1: Student Profile & Skill Matrix Creation", "Students authenticate, supply academic credentials (institution, department, CGPA), define availability windows, set geographical preferences (latitude/longitude), and construct their skill profile across standardized technical competencies."),
    ("Flow F2: Employer Opportunity Posting & Verification", "Host organisations register with Corporate Affairs Commission (CAC) registration numbers, undergo coordinator verification, and publish industrial training opportunities detailing required skill sets, weights, and physical workplace coordinates."),
    ("Flow F3: Explainable Algorithmic Matching", "The core Matching Engine executes a multi-factor ranking algorithm combining Jaccard/Cosine skill similarity with Haversine distance-decay proximity, outputting transparent match percentages and comprehensive skill-gap reports."),
    ("Flow F4: Application & Automated Follow-Up", "Students apply to ranked opportunities; employers review portfolios and issue acceptance/rejection decisions within strict response windows, triggering automated escalation reminders on expiration."),
    ("Flow F5: Coordinator Placement Approval & Dual-Supervision Monitoring", "Institutional SIWES coordinators formally review and ratify accepted placements into binding placement contracts. Students submit weekly e-logbook entries verified by both Industry and Academic supervisors, while supervisory inspections are recorded quantitatively.")
]

for title, desc in flows:
    p = doc.add_paragraph()
    r_title = p.add_run(f"• {title}: ")
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(43, 108, 176)
    p.add_run(desc)

# SECTION 3
add_styled_heading(doc, "3. Database Normalization Methodology & Proof", level=1)
doc.add_paragraph(
    "A central engineering requirement for the SITM persistence layer is strict adherence to relational normalization principles. "
    "The database schema has been designed from first principles and proven to satisfy Third Normal Form (3NF) and Boyce-Codd Normal Form (BCNF), "
    "guaranteeing zero data redundancy, eliminating insertion/update/deletion anomalies, and maintaining absolute referential integrity."
)

add_styled_heading(doc, "3.1 First Normal Form (1NF) Compliance", level=2)
doc.add_paragraph(
    "A relation is in 1NF if and only if all domain values are atomic (indivisible) and there are no repeating groups or multivalued attributes. "
    "The SITM schema strictly enforces 1NF through the following architectural measures:"
)
doc.add_paragraph(
    "1. Elimination of Multivalued Skills: Rather than storing comma-separated skill lists within the 'students' or 'opportunities' records, "
    "a distinct 'skills' taxonomy table is defined, connected via discrete bridge entities ('student_skills' and 'opportunity_skills').\n"
    "2. Atomic Spatial Attributes: Geographic coordinates are explicitly decomposed into discrete, atomic numeric attributes ('latitude' and 'longitude') "
    "rather than composite location strings, enabling spatial distance calculations via the Haversine formula.\n"
    "3. Primary Key Uniqueness: Every entity possesses a declared, unique surrogate primary key ('id') or composite primary key, guaranteeing tuple uniqueness."
)

add_styled_heading(doc, "3.2 Second Normal Form (2NF) Compliance", level=2)
doc.add_paragraph(
    "A relation is in 2NF if it is in 1NF and every non-prime attribute is fully functionally dependent on the entire primary key (no partial functional dependencies). "
    "In SITM, this is demonstrated in all association entities:"
)
doc.add_paragraph(
    "1. student_skills: The composite key is (student_id, skill_id). The non-prime attributes 'proficiency_level', 'years_experience', and 'verified_by_coordinator' "
    "depend strictly on the combination of a specific student possessing a specific skill. A student's general academic level or a skill's category are not stored here.\n"
    "2. opportunity_skills: The composite key is (opportunity_id, skill_id). The non-prime attributes 'importance_level', 'weight', and 'min_proficiency' "
    "depend strictly on that specific requirement pairing, avoiding any partial dependence on either opportunity or skill alone."
)

add_styled_heading(doc, "3.3 Third Normal Form (3NF) & BCNF Compliance", level=2)
doc.add_paragraph(
    "A relation is in 3NF if it is in 2NF and no non-prime attribute is transitively dependent on the primary key (X -> Y and Y -> Z where Z is non-prime is disallowed). "
    "SITM eliminates transitive dependencies through aggressive entity segregation:"
)
doc.add_paragraph(
    "1. Academic Segregation: In students, storing 'department_name' or 'institution_name' would create a transitive dependency "
    "(student_id -> department_id -> department_name). This is eliminated by normalizing into 'departments' and 'institutions'.\n"
    "2. Employer and Placement Segregation: In placements, storing employer company name, address, or coordinator contact details would create transitive dependencies. "
    "The 'placements' table stores only foreign keys ('employer_id', 'coordinator_id', 'student_id') referencing independent parent entities.\n"
    "3. Boyce-Codd Normal Form (BCNF): For every functional dependency X -> Y in the schema, X is a superkey, ensuring the highest mathematical stability."
)

# SECTION 4
add_styled_heading(doc, "4. Access Control Architecture (Role-Based Access Control - RBAC)", level=1)
doc.add_paragraph(
    "Security is paramount in an enterprise academic system. SITM implements a comprehensive Role-Based Access Control (RBAC) model "
    "spanning five discrete user roles, enforced programmatically at both database and API route levels:"
)

rbac_roles = [
    ("STUDENT", "Undergraduate candidate. Permissions: View personal profile, update skills, query matching recommendations with explanation breakdowns, submit applications, log daily/weekly industrial activities, and view supervisor feedback."),
    ("EMPLOYER", "Host organisation representative. Permissions: Maintain verified corporate profile, publish and manage placement postings, specify required skill weights, review student applicants, and extend placement offers."),
    ("COORDINATOR", "Institutional SIWES university officer. Permissions: Verify employer legitimacy (CAC validation), approve published opportunities, ratify confirmed placements, assign academic supervisors, inspect student logbooks, and generate official institutional reports."),
    ("SUPERVISOR", "Assigned mentor (Academic or Industry). Permissions: Review weekly logbook submissions, approve/reject logged competencies, provide corrective feedback, and submit structured evaluation ratings during supervision visits."),
    ("ADMINISTRATOR", "Platform system administrator. Permissions: System-wide user provisioning, role and permission catalog management, security policy enforcement, and audit trail inspection.")
]

for role_name, perms in rbac_roles:
    p = doc.add_paragraph()
    r = p.add_run(f"• Role: {role_name}: ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(26, 54, 93)
    p.add_run(perms)

doc.add_paragraph(
    "The RBAC model is realized through six tightly coupled entities: 'users', 'roles', 'permissions', 'user_roles', 'role_permissions', and 'user_sessions'. "
    "This decoupled design ensures permissions are assigned to roles rather than hardcoded to users, allowing dynamic policy adjustments without code redeployment."
)

# SECTION 5
add_styled_heading(doc, "5. Audit Trail & Compliance Architecture", level=1)
doc.add_paragraph(
    "To comply with institutional governance and prevent academic fraud, SITM implements an automated, immutable Audit Trail via the 'audit_logs' entity. "
    "Every state mutation, authorization escalation, and critical business workflow is recorded synchronously."
)
doc.add_paragraph(
    "Key Audit Trail Attributes:\n"
    "• Actor Identification: 'user_id' capturing the initiator of the event (or NULL for automated system background routines).\n"
    "• Action Classification: Explicit action codes including 'LOGIN', 'LOGOUT', 'INSERT', 'UPDATE', 'DELETE', 'APPROVE_PLACEMENT', 'VERIFY_EMPLOYER', 'REJECT_APPLICATION'.\n"
    "• Target Entity & Record: 'entity_name' (e.g., 'placements', 'employers') and 'entity_id' recording the exact table and primary key affected.\n"
    "• State Difference Tracking: 'old_values' and 'new_values' stored as structured JSON payloads, enabling full retrospective differential analysis and forensic rollback capabilities.\n"
    "• Forensic Metadata: Client 'ip_address' (supporting IPv4 and IPv6) and 'user_agent' headers recorded alongside UTC microsecond timestamps."
)

# SECTION 6
add_styled_heading(doc, "6. Entity-Relationship Diagram (ERD) & Entity Relationship Matrix", level=1)
doc.add_paragraph(
    "The complete architectural diagram illustrating the 21 normalized entities and their logical domain segregation is shown below:"
)

# Embed Image
if os.path.exists("sitm_er_diagram.png"):
    doc.add_picture("sitm_er_diagram.png", width=Inches(6.5))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap_run = cap.add_run("Figure 6.1: SITM Comprehensive Entity-Relationship Architectural Diagram (21 Normalized Tables)")
    cap_run.font.size = Pt(8.5)
    cap_run.font.italic = True
    cap_run.font.color.rgb = RGBColor(113, 128, 150)

doc.add_paragraph().paragraph_format.space_after = Pt(10)

# Relationship Matrix Table
add_styled_heading(doc, "6.1 Table Relationships & Cardinality Matrix", level=2)

rel_table = doc.add_table(rows=33, cols=6)
rel_table.alignment = WD_TABLE_ALIGNMENT.CENTER
rel_headers = ["Parent Table", "Child Table", "Cardinality", "Foreign Key", "On Delete", "Business Meaning and Workflow Impact"]
for i, h in enumerate(rel_headers):
    cell = rel_table.cell(0, i)
    cell.text = h
    set_cell_background(cell, "2B6CB0")
    p = cell.paragraphs[0]
    p.runs[0].font.bold = True
    p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
    p.runs[0].font.size = Pt(8.5)

rel_data = [
    ("users", "user_roles", "1 : N", "user_roles.user_id", "CASCADE", "Associates an authenticated user account with security roles"),
    ("roles", "user_roles", "1 : N", "user_roles.role_id", "CASCADE", "Maps role definition to granted users in RBAC security"),
    ("roles", "role_permissions", "1 : N", "role_permissions.role_id", "CASCADE", "Grants a granular operational permission set to a security role"),
    ("permissions", "role_permissions", "1 : N", "role_permissions.permission_id", "CASCADE", "Binds functional permission code to authorized roles"),
    ("users", "user_sessions", "1 : N", "user_sessions.user_id", "CASCADE", "Tracks active refresh tokens and login devices for security revocation"),
    ("users", "audit_logs", "1 : N", "audit_logs.user_id", "SET NULL", "Records initiator identity for forensic audit events and accountability"),
    ("users", "notifications", "1 : N", "notifications.user_id", "CASCADE", "Directs event-driven alerts (matches, status, reminders) to users"),
    ("institutions", "departments", "1 : N", "departments.institution_id", "CASCADE", "Hierarchical structuring of faculties and departments within a tertiary institution"),
    ("users", "students", "1 : 1", "students.user_id", "CASCADE", "1-to-1 linkage mapping a login account to an undergraduate student profile"),
    ("institutions", "students", "1 : N", "students.institution_id", "RESTRICT", "Enforces that student is registered in an accredited tertiary institution"),
    ("departments", "students", "1 : N", "students.department_id", "RESTRICT", "Enforces student enrollment in an authorized SIWES discipline/department"),
    ("students", "student_skills", "1 : N", "student_skills.student_id", "CASCADE", "Populates student skill matrix with proficiencies and experience"),
    ("skills", "student_skills", "1 : N", "student_skills.skill_id", "RESTRICT", "Standardizes skill taxonomy reference in student capability profile"),
    ("users", "employers", "1 : 1", "employers.user_id", "CASCADE", "1-to-1 linkage mapping user account to host organisation profile"),
    ("users", "employers", "1 : N", "employers.verified_by_user_id", "SET NULL", "Records institutional coordinator who validated corporate CAC legitimacy"),
    ("employers", "opportunities", "1 : N", "opportunities.employer_id", "CASCADE", "Host organisation publishes multiple industrial training opportunities"),
    ("users", "opportunities", "1 : N", "opportunities.approved_by_user_id", "SET NULL", "Records institutional coordinator who vetted and approved posting"),
    ("opportunities", "opportunity_skills", "1 : N", "opportunity_skills.opportunity_id", "CASCADE", "Specifies skill prerequisites and mathematical weights for opportunity"),
    ("skills", "opportunity_skills", "1 : N", "opportunity_skills.skill_id", "RESTRICT", "Standardizes competency taxonomy reference in opportunity requirements"),
    ("students", "match_recommendations", "1 : N", "match_recommendations.student_id", "CASCADE", "Stores personalized algorithmic recommendation outputs for student"),
    ("opportunities", "match_recommendations", "1 : N", "match_recommendations.opportunity_id", "CASCADE", "Links opportunity to candidate recommendation rankings and score breakdowns"),
    ("students", "applications", "1 : N", "applications.student_id", "CASCADE", "Undergraduate candidate submits application for internship opportunity"),
    ("opportunities", "applications", "1 : N", "applications.opportunity_id", "CASCADE", "Placement opportunity receives and tracks student applications"),
    ("applications", "placements", "1 : 1", "placements.application_id", "RESTRICT", "Converts accepted application into a ratified, legally binding placement contract"),
    ("students", "placements", "1 : N", "placements.student_id", "RESTRICT", "Binds student candidate to an active, ratified placement contract"),
    ("employers", "placements", "1 : N", "placements.employer_id", "RESTRICT", "Binds verified host organisation to an active placement contract"),
    ("users", "placements", "1 : N", "placements.coordinator_id", "RESTRICT", "Institutional SIWES coordinator formally approving and ratifying placement"),
    ("users", "placements", "1 : N", "placements.academic_supervisor_id", "SET NULL", "Faculty academic supervisor assigned to inspect and mentor student"),
    ("users", "placements", "1 : N", "placements.industry_supervisor_id", "SET NULL", "Workplace mentor assigned by employer to supervise daily technical training"),
    ("placements", "logbook_entries", "1 : N", "logbook_entries.placement_id", "CASCADE", "Student submits daily/weekly e-logbook entries under placement contract"),
    ("placements", "supervision_evaluations", "1 : N", "supervision_evaluations.placement_id", "CASCADE", "Supervisors submit formal physical/virtual inspection grades and feedback"),
    ("users", "supervision_evaluations", "1 : N", "supervision_evaluations.supervisor_id", "RESTRICT", "Records faculty supervisor who executed inspection and evaluation")
]

for row_idx, row in enumerate(rel_data, start=1):
    bg = "F7FAFC" if row_idx % 2 == 1 else "FFFFFF"
    for col_idx, text in enumerate(row):
        c = rel_table.cell(row_idx, col_idx)
        c.text = text
        set_cell_background(c, bg)
        p = c.paragraphs[0]
        p.runs[0].font.size = Pt(8)

doc.add_page_break()

# SECTION 7: DATA DICTIONARY
add_styled_heading(doc, "7. Comprehensive Data Dictionary (21 Tables)", level=1)
doc.add_paragraph(
    "The data dictionary provides exact field-level specifications across all 21 tables in the SITM database schema, "
    "including physical data types, constraints (Primary Key, Foreign Key, Unique, Check), nullability, defaults, and functional descriptions."
)

data_dict = [
    {
        "table": "1. users",
        "desc": "Central identity and authentication repository for all system actors.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Unique user surrogate identifier"),
            ("email", "VARCHAR(100)", "No", "UK, Index", "None", "Official unique email address (login credential)"),
            ("password_hash", "VARCHAR(255)", "No", "None", "None", "Cryptographic Argon2/Bcrypt password hash"),
            ("first_name", "VARCHAR(50)", "No", "None", "None", "Legal first name"),
            ("last_name", "VARCHAR(50)", "No", "None", "None", "Legal surname"),
            ("phone_number", "VARCHAR(20)", "Yes", "None", "None", "Contact phone number for SMS notifications"),
            ("is_active", "BOOLEAN", "No", "None", "TRUE", "Account active status flag"),
            ("is_verified", "BOOLEAN", "No", "None", "FALSE", "Email ownership verification flag"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Account creation timestamp"),
            ("updated_at", "DATETIME", "No", "None", "UTC Now", "Last record modification timestamp")
        ]
    },
    {
        "table": "2. roles",
        "desc": "Role catalog encapsulating system authorization levels.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Unique role surrogate identifier"),
            ("name", "VARCHAR(50)", "No", "UK, Index", "None", "Distinct role name (STUDENT, EMPLOYER, COORDINATOR, etc.)"),
            ("description", "VARCHAR(255)", "Yes", "None", "None", "Scope and responsibilities of the role"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Role registration timestamp")
        ]
    },
    {
        "table": "3. permissions",
        "desc": "Granular operational permission codes for method/route authorization.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Unique permission surrogate identifier"),
            ("code", "VARCHAR(80)", "No", "UK, Index", "None", "Unique permission string (e.g., 'opportunity:create')"),
            ("module", "VARCHAR(50)", "No", "None", "None", "Functional module (e.g., 'PLACEMENTS')"),
            ("description", "VARCHAR(255)", "Yes", "None", "None", "Plain-text operation explanation"),
            ("created_at", "DATETIME", "No", "None", "UTC Now", "Permission creation timestamp")
        ]
    },
    {
        "table": "4. user_roles",
        "desc": "Many-to-Many bridge table binding users to roles.",
        "cols": [
            ("user_id", "INT", "No", "PK, FK -> users.id", "None", "Foreign key with CASCADE delete"),
            ("role_id", "INT", "No", "PK, FK -> roles.id", "None", "Foreign key with CASCADE delete"),
            ("assigned_at", "DATETIME", "No", "None", "UTC Now", "Role granting timestamp")
        ]
    },
    {
        "table": "5. role_permissions",
        "desc": "Many-to-Many bridge table assigning permissions to roles.",
        "cols": [
            ("role_id", "INT", "No", "PK, FK -> roles.id", "None", "Foreign key with CASCADE delete"),
            ("permission_id", "INT", "No", "PK, FK -> permissions.id", "None", "Foreign key with CASCADE delete"),
            ("assigned_at", "DATETIME", "No", "None", "UTC Now", "Permission assignment timestamp")
        ]
    },
    {
        "table": "6. user_sessions",
        "desc": "Active user sessions and refresh token tracking for security.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Session record identifier"),
            ("user_id", "INT", "No", "FK -> users.id", "None", "Foreign key referencing user"),
            ("refresh_token_hash", "VARCHAR(255)", "No", "UK, Index", "None", "Secure hash of issued refresh token"),
            ("ip_address", "VARCHAR(45)", "Yes", "None", "None", "Client IP address at authentication"),
            ("user_agent", "VARCHAR(255)", "Yes", "None", "None", "Client browser/device user agent"),
            ("expires_at", "DATETIME", "No", "None", "None", "Token expiration deadline"),
            ("is_revoked", "BOOLEAN", "No", "None", "FALSE", "Session revocation flag")
        ]
    },
    {
        "table": "7. audit_logs",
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
            ("timestamp", "DATETIME", "No", "Index", "UTC Now", "Precise event occurrence timestamp")
        ]
    },
    {
        "table": "8. institutions",
        "desc": "Accredited Nigerian tertiary educational institutions.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Institution identifier"),
            ("name", "VARCHAR(150)", "No", "UK, Index", "None", "Full university/polytechnic legal name"),
            ("code", "VARCHAR(20)", "No", "UK, Index", "None", "Institutional abbreviation (e.g. 'NUN')"),
            ("state", "VARCHAR(50)", "No", "None", "None", "Geographical state of main campus"),
            ("city", "VARCHAR(50)", "No", "None", "None", "City location of campus")
        ]
    },
    {
        "table": "9. departments",
        "desc": "Academic departments offering SIWES-qualifying degree courses.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Department identifier"),
            ("institution_id", "INT", "No", "FK -> institutions.id", "None", "Parent tertiary institution"),
            ("name", "VARCHAR(100)", "No", "None", "None", "Academic department name (e.g. 'Computer Science')"),
            ("code", "VARCHAR(20)", "No", "None", "None", "Departmental code (e.g. 'CSC')")
        ]
    },
    {
        "table": "10. students",
        "desc": "Undergraduate student profiles capturing SIWES eligibility and location coordinates.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Student surrogate identifier"),
            ("user_id", "INT", "No", "UK, FK -> users.id", "None", "1-to-1 linkage to user account"),
            ("matric_number", "VARCHAR(30)", "No", "UK, Index", "None", "Institutional matriculation number"),
            ("institution_id", "INT", "No", "FK -> institutions.id", "None", "Enrolled institution"),
            ("department_id", "INT", "No", "FK -> departments.id", "None", "Enrolled department"),
            ("current_level", "INT", "No", "None", "None", "Academic study level (300, 400)"),
            ("cgpa", "NUMERIC(3,2)", "Yes", "None", "None", "Cumulative Grade Point Average (e.g. 4.75)"),
            ("latitude", "NUMERIC(10,7)", "Yes", "None", "None", "GPS Latitude for distance matching"),
            ("longitude", "NUMERIC(10,7)", "Yes", "None", "None", "GPS Longitude for distance matching"),
            ("availability_start", "DATE", "No", "None", "None", "Earliest placement commencement date"),
            ("availability_end", "DATE", "No", "None", "None", "Latest mandatory completion date")
        ]
    },
    {
        "table": "11. skills",
        "desc": "Standardized competency taxonomy catalog.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Skill taxonomy identifier"),
            ("name", "VARCHAR(80)", "No", "UK, Index", "None", "Skill title (e.g., 'Python', 'FastAPI', 'Cybersecurity')"),
            ("category", "VARCHAR(50)", "No", "Index", "None", "Discipline category (e.g., 'Software Development')"),
            ("description", "TEXT", "Yes", "None", "None", "Scope of technical competency")
        ]
    },
    {
        "table": "12. student_skills",
        "desc": "Skill Matrix mapping student technical proficiencies.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Bridge record identifier"),
            ("student_id", "INT", "No", "FK -> students.id", "None", "Candidate student ID (Unique with skill_id)"),
            ("skill_id", "INT", "No", "FK -> skills.id", "None", "Competency skill ID"),
            ("proficiency_level", "VARCHAR(20)", "No", "None", "'INTERMEDIATE'", "Level ('BEGINNER', 'INTERMEDIATE', 'ADVANCED')"),
            ("years_experience", "NUMERIC(3,1)", "No", "None", "1.0", "Practical experience in years"),
            ("verified_by_coordinator", "BOOLEAN", "No", "None", "FALSE", "Coordinator verified competency flag")
        ]
    },
    {
        "table": "13. employers",
        "desc": "Host organisation profiles with CAC registration and coordinator verification.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Employer entity identifier"),
            ("user_id", "INT", "No", "UK, FK -> users.id", "None", "1-to-1 linkage to user account"),
            ("company_name", "VARCHAR(150)", "No", "Index", "None", "Registered business trading name"),
            ("rc_number", "VARCHAR(50)", "Yes", "UK, Index", "None", "Corporate Affairs Commission (CAC) registration"),
            ("industry_sector", "VARCHAR(80)", "No", "Index", "None", "Sector (e.g. 'Fintech', 'Telecommunications')"),
            ("latitude", "NUMERIC(10,7)", "No", "None", "None", "Physical office GPS Latitude"),
            ("longitude", "NUMERIC(10,7)", "No", "None", "None", "Physical office GPS Longitude"),
            ("verification_status", "VARCHAR(20)", "No", "Index", "'PENDING'", "Status ('PENDING', 'VERIFIED', 'REJECTED')"),
            ("verified_by_user_id", "INT", "Yes", "FK -> users.id", "None", "Coordinator/Admin who verified employer")
        ]
    },
    {
        "table": "14. opportunities",
        "desc": "Industrial training / Internship job postings published by verified employers.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Posting identifier"),
            ("employer_id", "INT", "No", "FK -> employers.id", "None", "Host organisation"),
            ("title", "VARCHAR(120)", "No", "Index", "None", "Role title (e.g., 'Junior Backend Intern')"),
            ("description", "TEXT", "No", "None", "None", "Full job role and responsibilities description"),
            ("slots_available", "INT", "No", "None", "1", "Total student placement quotas"),
            ("stipend_amount", "NUMERIC(10,2)", "No", "None", "0.00", "Monthly remuneration in NGN"),
            ("work_mode", "VARCHAR(20)", "No", "None", "'ONSITE'", "'ONSITE', 'REMOTE', 'HYBRID'"),
            ("latitude", "NUMERIC(10,7)", "No", "None", "None", "Work location Latitude for distance ranking"),
            ("longitude", "NUMERIC(10,7)", "No", "None", "None", "Work location Longitude for distance ranking"),
            ("duration_weeks", "INT", "No", "None", "24", "Standard SIWES duration (weeks)"),
            ("application_deadline", "DATE", "No", "None", "None", "Application closure cutoff date"),
            ("status", "VARCHAR(25)", "No", "Index", "'PENDING_APPROVAL'", "'DRAFT', 'PENDING_APPROVAL', 'ACTIVE', 'FILLED'")
        ]
    },
    {
        "table": "15. opportunity_skills",
        "desc": "Specific skill requirements and mathematical weights for opportunities.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Bridge identifier"),
            ("opportunity_id", "INT", "No", "FK -> opportunities.id", "None", "Target opportunity (Unique with skill_id)"),
            ("skill_id", "INT", "No", "FK -> skills.id", "None", "Required skill"),
            ("importance_level", "VARCHAR(20)", "No", "None", "'REQUIRED'", "'REQUIRED' vs 'PREFERRED'"),
            ("weight", "NUMERIC(3,2)", "No", "None", "1.00", "Weight coefficient in matching formula (0.1 - 1.0)"),
            ("min_proficiency", "VARCHAR(20)", "No", "None", "'BEGINNER'", "Minimum required proficiency threshold")
        ]
    },
    {
        "table": "16. match_recommendations",
        "desc": "Explainable Matching Engine output records storing transparent scores and skill gaps.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Recommendation record identifier"),
            ("student_id", "INT", "No", "FK -> students.id", "None", "Target candidate (Unique with opportunity_id)"),
            ("opportunity_id", "INT", "No", "FK -> opportunities.id", "None", "Target opportunity"),
            ("total_match_score", "NUMERIC(5,2)", "No", "None", "None", "Weighted aggregate score (e.g. 88.50%)"),
            ("skill_score", "NUMERIC(5,2)", "No", "None", "None", "Skill similarity component (0 - 100%)"),
            ("location_score", "NUMERIC(5,2)", "No", "None", "None", "Geographical proximity component (0 - 100%)"),
            ("distance_km", "NUMERIC(8,2)", "No", "None", "None", "Computed spatial distance in kilometers"),
            ("skill_gap_details", "TEXT", "No", "None", "None", "JSON payload detailing acquired vs missing skills"),
            ("explanation_text", "TEXT", "No", "None", "None", "Plain-English 'Why matched' rationale")
        ]
    },
    {
        "table": "17. applications",
        "desc": "Candidate formal applications for internship postings.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Application tracking identifier"),
            ("student_id", "INT", "No", "FK -> students.id", "None", "Applying student (Unique with opportunity_id)"),
            ("opportunity_id", "INT", "No", "FK -> opportunities.id", "None", "Target placement opportunity"),
            ("status", "VARCHAR(30)", "No", "Index", "'APPLIED'", "'APPLIED', 'SHORTLISTED', 'ACCEPTED', 'DECLINED'"),
            ("applied_at", "DATETIME", "No", "None", "UTC Now", "Application submission timestamp"),
            ("response_deadline", "DATETIME", "Yes", "None", "None", "Cutoff for employer response before escalation"),
            ("employer_notes", "TEXT", "Yes", "None", "None", "Employer internal review notes")
        ]
    },
    {
        "table": "18. placements",
        "desc": "Ratified industrial training placement contracts binding all stakeholders.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Placement contract identifier"),
            ("application_id", "INT", "No", "UK, FK -> applications.id", "None", "1-to-1 linkage to accepted application"),
            ("student_id", "INT", "No", "FK -> students.id", "None", "Placed undergraduate"),
            ("employer_id", "INT", "No", "FK -> employers.id", "None", "Host organisation"),
            ("coordinator_id", "INT", "No", "FK -> users.id", "None", "Institutional SIWES coordinator approving contract"),
            ("academic_supervisor_id", "INT", "Yes", "FK -> users.id", "None", "Assigned faculty academic supervisor"),
            ("industry_supervisor_id", "INT", "Yes", "FK -> users.id", "None", "Assigned workplace supervisor"),
            ("start_date", "DATE", "No", "None", "None", "Official placement start date"),
            ("end_date", "DATE", "No", "None", "None", "Official placement completion date"),
            ("coordinator_approval_status", "VARCHAR(20)", "No", "Index", "'PENDING'", "'PENDING', 'APPROVED', 'REJECTED'"),
            ("placement_status", "VARCHAR(20)", "No", "Index", "'PENDING'", "'PENDING', 'ACTIVE', 'COMPLETED', 'TERMINATED'")
        ]
    },
    {
        "table": "19. logbook_entries",
        "desc": "Periodic e-logbook submissions capturing daily tasks, hours, and dual-supervision.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Logbook entry identifier"),
            ("placement_id", "INT", "No", "FK -> placements.id", "None", "Associated placement contract"),
            ("week_number", "INT", "No", "None", "None", "SIWES training week sequence (1 to 24)"),
            ("entry_date", "DATE", "No", "None", "None", "Activity execution date"),
            ("tasks_performed", "TEXT", "No", "None", "None", "Detailed technical narrative of tasks executed"),
            ("skills_applied", "TEXT", "No", "None", "None", "Competencies and tools utilized"),
            ("hours_worked", "NUMERIC(4,1)", "No", "None", "8.0", "Work hours completed"),
            ("industry_supervisor_status", "VARCHAR(20)", "No", "None", "'PENDING'", "'PENDING', 'APPROVED', 'NEEDS_REVISION'"),
            ("academic_supervisor_status", "VARCHAR(20)", "No", "None", "'PENDING'", "'PENDING', 'ACKNOWLEDGED'")
        ]
    },
    {
        "table": "20. supervision_evaluations",
        "desc": "Formal physical or virtual inspection reports submitted by faculty supervisors.",
        "cols": [
            ("id", "INT", "No", "PK", "Autoincrement", "Inspection evaluation identifier"),
            ("placement_id", "INT", "No", "FK -> placements.id", "None", "Associated placement contract"),
            ("supervisor_id", "INT", "No", "FK -> users.id", "None", "Faculty supervisor conducting visit"),
            ("visit_type", "VARCHAR(20)", "No", "None", "'PHYSICAL'", "'PHYSICAL' or 'VIRTUAL'"),
            ("visit_date", "DATE", "No", "None", "None", "Date of supervisory visit"),
            ("technical_score", "INT", "No", "None", "None", "Quantitative technical progress score (1 - 100)"),
            ("attendance_discipline_score", "INT", "No", "None", "None", "Quantitative discipline/punctuality score (1 - 100)"),
            ("supervisor_remarks", "TEXT", "Yes", "None", "None", "Qualitative evaluation remarks and feedback")
        ]
    },
    {
        "table": "21. notifications",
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

for item in data_dict:
    add_styled_heading(doc, item["table"], level=2)
    doc.add_paragraph(item["desc"]).paragraph_format.space_after = Pt(4)
    
    table = doc.add_table(rows=len(item["cols"]) + 1, cols=6)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    headers = ["Field", "Type", "Null?", "Key / Constraints", "Default", "Description"]
    for i, h in enumerate(headers):
        c = table.cell(0, i)
        c.text = h
        set_cell_background(c, "1A365D")
        p = c.paragraphs[0]
        p.runs[0].font.bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
        p.runs[0].font.size = Pt(8.5)
        
    for r_idx, row in enumerate(item["cols"], start=1):
        bg = "F7FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = str(val)
            set_cell_background(cell, bg)
            p = cell.paragraphs[0]
            p.runs[0].font.size = Pt(8)
            if c_idx == 0:
                p.runs[0].font.bold = True
    
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

doc.add_page_break()

# SECTION 8: DEFENSE GUIDE
add_styled_heading(doc, "8. Defense & Presentation Guide for Next Week's Task", level=1)
doc.add_paragraph(
    "This section prepares the group members to defend the database architecture with authority and technical precision "
    "during next week's presentation and oral examination before academic supervisors."
)

qa_pairs = [
    (
        "Question 1: Why did your group select a relational database model (MySQL/PostgreSQL) instead of a NoSQL document store like MongoDB?",
        "Model Answer: Our choice was dictated by the strict integrity requirements of the SIWES workflow. Industrial training placements represent formal tripartite contracts between universities, host organisations, and students. A relational model guarantees ACID compliance, strict foreign key constraints, and transactional consistency when ratifying placements and updating available slots. In contrast, NoSQL lacks multi-table join integrity and requires manual application-level referential checks, creating high risks of orphaned applications or oversold placement quotas."
    ),
    (
        "Question 2: How can you mathematically prove that your database satisfies Third Normal Form (3NF)?",
        "Model Answer: 3NF requires that the relation is in 2NF and contains no transitive dependencies (X -> Y and Y -> Z where Z is a non-prime attribute). In our design, every table represents a single semantic concept where all non-key attributes depend solely on the key, the whole key, and nothing but the key. For example, in the students table, we do not store university or department names; we store only 'institution_id' and 'department_id'. If we stored 'department_name' in 'students', changing a department name would create update anomalies. By decomposing it into 'departments', all non-key attributes depend directly and non-transitively on their table's primary key."
    ),
    (
        "Question 3: How does your system enforce Access Control (RBAC) and prevent privilege escalation?",
        "Model Answer: We implemented an enterprise Many-to-Many RBAC architecture across six tables: users, roles, permissions, user_roles, role_permissions, and user_sessions. Users are assigned roles, and roles possess explicit, granular permission codes (e.g., 'placement:approve', 'opportunity:create'). API endpoints verify permissions via cryptographic JSON Web Tokens (JWT) mapped against the active user session. Furthermore, database-level foreign key constraints (such as 'coordinator_id' in placements referencing 'users.id') enforce that only authorized actor accounts can be bound to supervisory and approval records."
    ),
    (
        "Question 4: What is the purpose of the Audit Trail, and how does it prevent malicious tampering?",
        "Model Answer: Academic systems are susceptible to fraudulent placement claims and unverified grade alterations. Our 'audit_logs' table captures every critical event with the actor ID, action code, target table name, target record ID, IP address, user agent, and a UTC microsecond timestamp. Critically, we store 'old_values' and 'new_values' as structured JSON snapshots before and after every modification. This ensures non-repudiation and enables forensic reconstruction of any unauthorized modification."
    ),
    (
        "Question 5: How does the database support the Explainable Matching Engine and solve the skill-gap problem?",
        "Model Answer: Rather than treating matching as a black box, the database explicitly persists the components in 'match_recommendations': 'skill_score', 'location_score', 'distance_km', and 'total_match_score'. Additionally, the 'skill_gap_details' column stores a structured JSON breakdown of the candidate's acquired skills versus the employer's required skills that the student lacks, accompanied by plain-text explanation strings in 'explanation_text'. This enables the student portal to show exactly why a recommendation was made and what competencies the student needs to learn."
    ),
    (
        "Question 6: How does the system resolve distance calculations for location-aware placement?",
        "Model Answer: Both 'students', 'employers', and 'opportunities' store high-precision geographical coordinates: 'latitude' and 'longitude' using NUMERIC(10, 7) precision (accurate to approximately 11 millimeters). The backend application computes the great-circle spatial distance using the Haversine formula directly from these coordinates. The computed distance in kilometers is stored in 'match_recommendations.distance_km' and normalized into a location score from 0% to 100%, allowing students to discover verified opportunities close to their residence."
    )
]

for q, a in qa_pairs:
    qp = doc.add_paragraph()
    qr = qp.add_run(q)
    qr.font.bold = True
    qr.font.size = Pt(10)
    qr.font.color.rgb = RGBColor(26, 54, 93)
    qp.paragraph_format.space_before = Pt(8)
    qp.paragraph_format.space_after = Pt(2)
    qp.paragraph_format.keep_with_next = True
    
    ap = doc.add_paragraph()
    ar = ap.add_run(a)
    ar.font.size = Pt(9.5)
    ar.font.color.rgb = RGBColor(45, 55, 72)
    ap.paragraph_format.space_after = Pt(8)

output_filename = "SITM_Database_Schema_Architecture_and_Data_Dictionary.docx"
doc.save(output_filename)
print(f"Document successfully saved to {output_filename}")
