# Step 06: EER Diagram & Entity Relationship Matrix

**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Document:** Chapter 6 — Complete Referential Integrity & Relationship Matrix  

---

### 6.1 Architectural Cardinality Overview
The SITM relational persistence layer comprises **21 normalized tables** and **32 distinct foreign key relationships**:
- **One-to-One (1 : 1):** 3 relationships (`users` $\leftrightarrow$ `students`, `users` $\leftrightarrow$ `employers`, `applications` $\leftrightarrow$ `placements`).
- **Many-to-Many (M : N):** 4 relationships resolved via bridge tables (`user_roles`, `role_permissions`, `student_skills`, `opportunity_skills`).
- **One-to-Many (1 : N):** 25 relationships managing hierarchies, operational flows, and monitoring contracts.

---

### 6.2 Table Relationships & Cardinality Matrix (All 32 Foreign Keys)

| Parent Table | Child Table | Cardinality | Foreign Key Column | On Delete | Business Impact |
|---|---|:---:|---|:---:|---|
| `users` | `user_roles` | 1 : N | `user_roles.user_id` | CASCADE | Connects user to security roles. |
| `roles` | `user_roles` | 1 : N | `user_roles.role_id` | CASCADE | Maps role definition to granted users. |
| `roles` | `role_permissions` | 1 : N | `role_permissions.role_id` | CASCADE | Binds permission codes to security roles. |
| `permissions` | `role_permissions` | 1 : N | `role_permissions.permission_id` | CASCADE | Associates granular code with role. |
| `users` | `user_sessions` | 1 : N | `user_sessions.user_id` | CASCADE | Tracks active login sessions and tokens. |
| `users` | `audit_logs` | 1 : N | `audit_logs.user_id` | SET NULL | Preserves audit record if user is purged. |
| `users` | `notifications` | 1 : N | `notifications.user_id` | CASCADE | Delivers notifications to user inbox. |
| `institutions` | `departments` | 1 : N | `departments.institution_id` | CASCADE | Hierarchical structure of university faculties. |
| `users` | `students` | 1 : 1 | `students.user_id` | CASCADE | 1-to-1 profile specialization for students. |
| `institutions` | `students` | 1 : N | `students.institution_id` | RESTRICT | Blocks deleting university if students enrolled. |
| `departments` | `students` | 1 : N | `students.department_id` | RESTRICT | Blocks deleting department if students enrolled. |
| `students` | `student_skills` | 1 : N | `student_skills.student_id` | CASCADE | Connects student to competency ratings. |
| `skills` | `student_skills` | 1 : N | `student_skills.skill_id` | RESTRICT | Blocks deleting skill taxonomy if in use. |
| `users` | `employers` | 1 : 1 | `employers.user_id` | CASCADE | 1-to-1 profile specialization for employers. |
| `users` | `employers` | 1 : N | `employers.verified_by_user_id` | SET NULL | Records coordinator who verified company. |
| `employers` | `opportunities` | 1 : N | `opportunities.employer_id` | CASCADE | Company posts multiple internship openings. |
| `users` | `opportunities` | 1 : N | `opportunities.approved_by_user_id` | SET NULL | Records coordinator who vetted posting. |
| `opportunities` | `opportunity_skills` | 1 : N | `opportunity_skills.opportunity_id` | CASCADE | Associates required skills with opening. |
| `skills` | `opportunity_skills` | 1 : N | `opportunity_skills.skill_id` | RESTRICT | Blocks deleting skill if required by job. |
| `students` | `match_recommendations` | 1 : N | `match_recommendations.student_id` | CASCADE | Stores AI match recommendation outputs. |
| `opportunities` | `match_recommendations` | 1 : N | `match_recommendations.opportunity_id` | CASCADE | Connects job to recommendation rankings. |
| `students` | `applications` | 1 : N | `applications.student_id` | CASCADE | Student submits multiple applications. |
| `opportunities` | `applications` | 1 : N | `applications.opportunity_id` | CASCADE | Opportunity receives applications. |
| `applications` | `placements` | 1 : 1 | `placements.application_id` | RESTRICT | Converts accepted application into contract. |
| `students` | `placements` | 1 : N | `placements.student_id` | RESTRICT | Binds student to active placement contract. |
| `employers` | `placements` | 1 : N | `placements.employer_id` | RESTRICT | Binds employer to active placement contract. |
| `users` | `placements` | 1 : N | `placements.coordinator_id` | RESTRICT | Coordinator who ratified placement contract. |
| `users` | `placements` | 1 : N | `placements.academic_supervisor_id` | SET NULL | Assigned faculty supervisor for student. |
| `users` | `placements` | 1 : N | `placements.industry_supervisor_id` | SET NULL | Assigned workplace mentor for student. |
| `placements` | `logbook_entries` | 1 : N | `logbook_entries.placement_id` | CASCADE | Weekly logbook submissions under contract. |
| `placements` | `supervision_evaluations` | 1 : N | `supervision_evaluations.placement_id` | CASCADE | Supervisor inspection visits and grades. |
| `users` | `supervision_evaluations` | 1 : N | `supervision_evaluations.supervisor_id` | RESTRICT | Faculty supervisor who conducted visit. |
