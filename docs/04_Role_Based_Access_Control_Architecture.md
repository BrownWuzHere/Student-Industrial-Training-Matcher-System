# Step 04: Role-Based Access Control (RBAC) Architecture

**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Document:** Chapter 4 — Security & Access Control Model  

---

### 4.1 RBAC Design & Principle
Security and data privacy are paramount in an enterprise academic system. SITM implements a comprehensive **Role-Based Access Control (RBAC)** architecture decoupled from user accounts. Permissions are assigned to roles, and roles are assigned to users, allowing access policies to change dynamically without rewriting application routes.

---

### 4.2 The 5 System Roles & Authorization Boundaries

| Role | Scope | Key Permissions & Responsibilities |
|---|---|---|
| **STUDENT** | Undergraduate Candidate | View personal profile, update skills matrix, query algorithmic recommendations, submit internship applications, log weekly activities, view supervisor feedback. |
| **EMPLOYER** | Host Organisation | Maintain verified company profile, publish and manage opportunity postings, define required skill weights, review student applications, extend placement offers. |
| **COORDINATOR** | University SIWES Officer | Validate employer CAC legitimacy, approve published opportunities, ratify confirmed placements, assign academic supervisors, inspect e-logbooks, generate institutional reports. |
| **SUPERVISOR** | Faculty / Industry Mentor | Review and sign off weekly logbook submissions, approve/reject logged competencies, provide corrective feedback, record quantitative inspection scores. |
| **ADMINISTRATOR** | Platform Superuser | System-wide user provisioning, manage role/permission catalogs, enforce security policies, inspect immutable audit trail logs. |

---

### 4.3 The 6 RBAC Entities
1. `users`: Master identity record (email, password hash, status).
2. `roles`: Role catalog (`STUDENT`, `EMPLOYER`, `COORDINATOR`, `SUPERVISOR`, `ADMINISTRATOR`).
3. `permissions`: Granular operation codes (`placement:approve`, `opportunity:create`, `logbook:sign`).
4. `user_roles`: Many-to-Many bridge binding users to roles.
5. `role_permissions`: Many-to-Many bridge assigning permission codes to roles.
6. `user_sessions`: Active JWT refresh tokens and client device tracking for immediate session revocation.
