# ITGC Review of a Simulated Financial Application (`FinCore ERP`)

A simulated **IT General Controls (ITGC)** review project evaluating access management, change management, and backup/recovery controls for a fictional financial application (**FinCore ERP**) using synthetic datasets, SQL queries, Excel audit workpapers, and a management findings report.

> **Disclaimer:** All organizations, systems, users, tickets, logs, and audit exceptions in this repository are **100% synthetic** and created solely for educational and portfolio demonstration purposes. No real data from any employer, client, or institution is used.

---

## 1. Project Overview & Audit Objective

**FinCore ERP** is a simulated core financial application supporting general ledger entries, accounts payable/receivable workflows, and financial reporting. Weaknesses in ITGCs can compromise data integrity, allow unauthorized access or changes, and undermine reliance on automated controls and financial reports.

The objective of this simulated review is to demonstrate end-to-end IT audit execution:
- Map key ITGC business/technical workflows and identify control points.
- Build a **Risk and Control Matrix (RCM)** linking risks, control objectives, control activities, owners, frequencies, evidence, and test procedures.
- Generate realistic synthetic datasets and run **SQL / Excel** procedures to detect control exceptions.
- Document **Design Effectiveness (ToD)** and **Operating Effectiveness (ToE)** in working papers, including sampling rationale, exceptions, and scope limitations.
- Summarize key findings and practical remediation actions in a concise 2-page report.

---

## 2. Scope & In-Scope ITGC Domains

| Domain | In-Scope Processes / Controls | Primary Risk Addressed |
| :--- | :--- | :--- |
| **Access Management** | Joiner–Mover–Leaver (JML), user provisioning, termination deactivation, Segregation of Duties (SoD) | Unauthorized access, active accounts for terminated staff, conflicting financial roles |
| **Change Management** | Change request/approval, UAT sign-off, separation of duties between developer and production deployer | Unauthorized, untested, or self-approved changes reaching production |
| **Backup & Recovery** | Scheduled backups, backup job monitoring, restoration testing *(conceptual & RCM/WP coverage)* | Data loss or inability to recover financial records after an incident |

---

## 3. Repository Structure

```text
itgc-review-fincore/
├── 01_Process_Maps/              # Process flows (JML, Change Management, Backup & Recovery)
├── 02_RCM/                       # Risk and Control Matrix (FinCore_ITGC_RCM.xlsx)
├── 03_Simulated_Data/            # Synthetic CSV files (HR terminations, users/roles, access requests, changes)
├── 04_Audit_Testing_Scripts/     # SQL queries for exception detection
├── 05_Working_Papers/            # ToD / ToE test sheets, sampling notes, exceptions, limitations
├── 06_Final_Report/              # 2-page management findings & remediation report
├── generate_data.py              # Script to generate synthetic datasets with seeded exceptions
├── run_audit.py                  # Script to load CSVs into SQLite and execute audit checks
└── README.md