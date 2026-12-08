import csv
import os
from datetime import datetime, timedelta
import random

os.makedirs("03_Simulated_Data", exist_ok=True)
random.seed(42)

# 1. hr_terminations.csv (15 nhân sự nghỉ việc)
terminations = []
for i in range(1, 16):
    emp_id = f"EMP{i:03d}"
    term_date = datetime(2026, 6, 1) + timedelta(days=i * 10)
    terminations.append({
        "emp_id": emp_id,
        "full_name": f"Employee {i:03d}",
        "department": random.choice(["Finance", "AP", "GL", "IT", "Operations"]),
        "termination_date": term_date.strftime("%Y-%m-%d"),
        "status": "Terminated"
    })

with open("03_Simulated_Data/hr_terminations.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["emp_id", "full_name", "department", "termination_date", "status"])
    writer.writeheader()
    writer.writerows(terminations)

# 2. app_users_roles.csv (30 dòng phân quyền)
users_roles = []
for i in range(1, 31):
    emp_id = f"EMP{i:03d}"
    user_id = f"USR{i:03d}"
    role = random.choice(["AP_Clerk", "AP_Approver", "GL_Accountant", "Viewer"])
    status = "Disabled" if i <= 15 else "Active"
    last_login = (datetime(2026, 5, 25) + timedelta(days=i * 9)).strftime("%Y-%m-%d")
    created_date = "2026-01-15"
    users_roles.append({
        "user_id": user_id,
        "emp_id": emp_id,
        "role_name": role,
        "account_status": status,
        "last_login": last_login,
        "created_date": created_date
    })

# Cài cắm LỖI 1: EMP003 đã nghỉ việc nhưng tài khoản vẫn Active và login sau ngày nghỉ
for row in users_roles:
    if row["emp_id"] == "EMP003":
        row["account_status"] = "Active"
        row["last_login"] = "2026-08-20"

# Cài cắm LỖI 2: EMP020 vừa có AP_Clerk vừa có AP_Approver (vi phạm SoD)
users_roles.append({
    "user_id": "USR020_B",
    "emp_id": "EMP020",
    "role_name": "AP_Approver",
    "account_status": "Active",
    "last_login": "2026-11-10",
    "created_date": "2026-03-01"
})
for row in users_roles:
    if row["emp_id"] == "EMP020":
        row["role_name"] = "AP_Clerk"
        row["account_status"] = "Active"

with open("03_Simulated_Data/app_users_roles.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["user_id", "emp_id", "role_name", "account_status", "last_login", "created_date"]
    )
    writer.writeheader()
    writer.writerows(users_roles)

# 3. access_requests.csv (20 phiếu cấp quyền)
access_requests = []
for i in range(1, 21):
    req_date = datetime(2026, 2, 1) + timedelta(days=i * 12)
    access_requests.append({
        "ticket_id": f"REQ{i:03d}",
        "emp_id": f"EMP{(i % 30) + 1:03d}",
        "requested_role": random.choice(["AP_Clerk", "AP_Approver", "GL_Accountant"]),
        "approved_by": "MGR_FIN",
        "approval_status": "Approved",
        "approved_date": req_date.strftime("%Y-%m-%d")
    })

with open("03_Simulated_Data/access_requests.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["ticket_id", "emp_id", "requested_role", "approved_by", "approval_status", "approved_date"]
    )
    writer.writeheader()
    writer.writerows(access_requests)

# 4. change_tickets.csv (25 lần deploy lên Production)
changes = []
for i in range(1, 26):
    rel_date = datetime(2026, 3, 1) + timedelta(days=i * 10)
    dev = f"DEV{(i % 4) + 1:02d}"
    rel_mgr = "REL_MGR_01"
    changes.append({
        "change_id": f"CHG{i:03d}",
        "release_date": rel_date.strftime("%Y-%m-%d"),
        "developer_id": dev,
        "approver_id": "CAB_LEAD",
        "deployed_by": rel_mgr,
        "uat_signoff": "Yes",
        "status": "Approved"
    })

# Cài cắm LỖI 3: CHG008 thiếu UAT sign-off và chưa Approved nhưng vẫn lên Prod
changes[7]["uat_signoff"] = "No"
changes[7]["status"] = "Pending"

# Cài cắm LỖI 4: CHG017 do chính Developer tự deploy (developer_id == deployed_by)
changes[16]["deployed_by"] = changes[16]["developer_id"]

with open("03_Simulated_Data/change_tickets.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["change_id", "release_date", "developer_id", "approver_id", "deployed_by", "uat_signoff", "status"]
    )
    writer.writeheader()
    writer.writerows(changes)

print("Đã tạo xong 4 file CSV trong thư mục 03_Simulated_Data/")