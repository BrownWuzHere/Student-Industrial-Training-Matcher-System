# Step 05: Audit Trail & Compliance Architecture

**System:** Smart Internship / Industrial Training Matcher System (SITM)  
**Document:** Chapter 5 — Security Compliance & Forensic Logging  

---

### 5.1 Purpose & Governance Standards
Academic platforms are susceptible to fraud—such as fake placement approvals or altered logbook evaluations. SITM implements an automated, immutable **Audit Trail** via the `audit_logs` table. Every security event and state mutation is logged synchronously to guarantee non-repudiation.

---

### 5.2 Key Audit Trail Attributes

| Attribute | Data Type | Functional Description |
|---|---|---|
| `id` | `INT (PK)` | Unique audit record surrogate identifier. |
| `user_id` | `INT (FK)` | The actor who initiated the event (or `NULL` for automated background routines). |
| `action` | `VARCHAR(50)` | Explicit action code (`LOGIN`, `APPROVE_PLACEMENT`, `VERIFY_EMPLOYER`, `REJECT_APPLICATION`). |
| `entity_name` | `VARCHAR(50)` | The target database table modified (e.g., `placements`, `employers`). |
| `entity_id` | `VARCHAR(50)` | Primary key value of the record that was created or mutated. |
| `old_values` | `TEXT (JSON)` | Snapshot of database record fields **before** mutation (for differential analysis). |
| `new_values` | `TEXT (JSON)` | Snapshot of database record fields **after** mutation (for validation and forensic rollback). |
| `ip_address` | `VARCHAR(45)` | Client IPv4 or IPv6 network address at the time of the action. |
| `timestamp` | `DATETIME` | UTC microsecond timestamp of the event. |

---

### 5.3 Forensic Differential Analysis Example
When a coordinator ratifies a placement, the system records:
```json
{
  "action": "APPROVE_PLACEMENT",
  "entity_name": "placements",
  "entity_id": "42",
  "old_values": { "coordinator_approval_status": "PENDING", "placement_status": "PENDING" },
  "new_values": { "coordinator_approval_status": "APPROVED", "placement_status": "ACTIVE" }
}
```
This enables complete reconstructive tracing of every sensitive action across the platform.
