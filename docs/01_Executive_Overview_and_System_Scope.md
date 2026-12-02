# Step 01: Executive Overview & System Scope

**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Document:** Chapter 1 — System Scope & Problem Domain  
**Target Group:** Nile University of Nigeria, Computer Science Group 20  

---

### 1.1 Problem Statement & Background
Under the Nigerian Students' Industrial Work Experience Scheme (SIWES), undergraduate students encounter systemic friction that delays academic progress and reduces industrial preparedness. SITM eliminates four documented placement failures:
1. **Authentic Placement Discovery Gaps:** Students resort to cold calling unverified organisations, leading to fraudulent or non-qualifying placements.
2. **Skill Mismatch & Blind Matching:** Traditional placement ignores the technical skill matrix of candidates, pairing students with roles where they gain no relevant experience.
3. **Lack of Institutional Verification:** University SIWES coordinators lack a central administrative channel to vet host organisations (via CAC corporate registration) before placements are approved.
4. **Absence of Real-time Dual-Supervision:** Paper logbooks are prone to forgery and lack timely feedback from both industry and faculty supervisors.

### 1.2 System Scope & Relational Persistence
To meet enterprise and academic accreditation standards, the SITM system implements a **21-table normalized relational persistence layer** engineered in MySQL/PostgreSQL. 

Key attributes of the architecture:
- **Zero Redundancy:** Satisfies 3NF and BCNF to prevent update and deletion anomalies.
- **Granular RBAC Security:** Dynamic role and permission catalogs for 5 system roles.
- **Explainable Matching Engine:** Multi-factor scoring combining Jaccard/Cosine skill similarity with atomic Haversine geographical distance ranking.
- **Dual-Supervision Workflow:** Direct tripartite contracts binding the student, host company, and faculty supervisor with weekly verified e-logbooks.
- **Forensic Auditability:** Complete JSON delta audit trail capturing actor, table, old values, and new values for non-repudiation.
