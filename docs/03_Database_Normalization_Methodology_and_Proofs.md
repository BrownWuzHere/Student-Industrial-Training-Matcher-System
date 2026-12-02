# Step 03: Database Normalization Methodology & Proofs

**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Document:** Chapter 3 — Relational Normalization Proof (1NF, 2NF, 3NF & BCNF)  

---

### 3.1 First Normal Form (1NF) Compliance
A relation is in 1NF if and only if all domain values are **atomic (indivisible)** and there are **no repeating groups or multivalued attributes**.

SITM enforces 1NF through:
1. **Elimination of Multivalued Skills:** Skills are never stored as comma-separated strings inside `students` or `opportunities`. Instead, an independent `skills` table is established, connected via discrete bridge entities (`student_skills` and `opportunity_skills`).
2. **Atomic Spatial Coordinates:** Geographical locations are stored as discrete, atomic numbers (`latitude` and `longitude` as `NUMERIC(10, 7)`) rather than composite address strings, enabling accurate trigonometric calculation via the Haversine formula.
3. **Tuple Uniqueness:** Every table declares a surrogate primary key (`id`) or composite primary key, guaranteeing absolute tuple uniqueness.

---

### 3.2 Second Normal Form (2NF) Compliance
A relation is in 2NF if it is in 1NF and **every non-prime attribute is fully functionally dependent on the entire primary key** (no partial functional dependencies).

In SITM, all association tables strictly satisfy 2NF:
- **`student_skills`:** The composite primary key is `(student_id, skill_id)`. The non-prime attributes `proficiency_level`, `years_experience`, and `verified_by_coordinator` depend strictly on both the student and the skill together. General student details (like CGPA) and skill details (like category) are kept in their own tables.
- **`opportunity_skills`:** The composite key is `(opportunity_id, skill_id)`. The non-prime attributes `importance_level`, `weight`, and `min_proficiency` depend solely on the combination of that specific job requiring that specific skill.

---

### 3.3 Third Normal Form (3NF) & BCNF Compliance
A relation is in 3NF if it is in 2NF and **no non-prime attribute is transitively dependent on the primary key** ($X ightarrow Y$ and $Y ightarrow Z$ where $Z$ is non-prime is disallowed).

SITM eliminates transitive dependencies through systematic entity segregation:
1. **Academic Segregation:** In `students`, storing `department_name` or `institution_name` would create a transitive dependency (`student_id` $ightarrow$ `department_id` $ightarrow$ `department_name`). This is normalized into `institutions` and `departments`.
2. **Employer & Placement Segregation:** In `placements`, storing company names or coordinator contact details would create transitive dependencies. The `placements` table stores only foreign keys (`employer_id`, `coordinator_id`, `student_id`) pointing to the parent entities.
3. **Boyce-Codd Normal Form (BCNF):** For every non-trivial functional dependency $X ightarrow Y$ across the entire schema, $X$ is a superkey. This mathematical guarantee ensures total absence of insertion, update, and deletion anomalies.
