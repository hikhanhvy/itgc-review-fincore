import csv
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

# Tạo bảng
cur.execute("""
CREATE TABLE hr_terminations (
    emp_id TEXT, full_name TEXT, department TEXT, termination_date TEXT, status TEXT
)
""")
cur.execute("""
CREATE TABLE app_users_roles (
    user_id TEXT, emp_id TEXT, role_name TEXT, account_status TEXT, last_login TEXT, created_date TEXT
)
""")
cur.execute("""
CREATE TABLE change_tickets (
    change_id TEXT, release_date TEXT, developer_id TEXT, approver_id TEXT, deployed_by TEXT, uat_signoff TEXT, status TEXT
)
""")

def load_csv(csv_path, insert_sql, columns):
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [tuple(r[c] for c in columns) for r in reader]
    cur.executemany(insert_sql, rows)

load_csv(
    "03_Simulated_Data/hr_terminations.csv",
    "INSERT INTO hr_terminations VALUES (?, ?, ?, ?, ?)",
    ["emp_id", "full_name", "department", "termination_date", "status"]
)
load_csv(
    "03_Simulated_Data/app_users_roles.csv",
    "INSERT INTO app_users_roles VALUES (?, ?, ?, ?, ?, ?)",
    ["user_id", "emp_id", "role_name", "account_status", "last_login", "created_date"]
)
load_csv(
    "03_Simulated_Data/change_tickets.csv",
    "INSERT INTO change_tickets VALUES (?, ?, ?, ?, ?, ?, ?)",
    ["change_id", "release_date", "developer_id", "approver_id", "deployed_by", "uat_signoff", "status"]
)

print("=== TEST 1: Nhân sự đã nghỉ việc nhưng tài khoản vẫn Active hoặc login sau ngày nghỉ ===")
cur.execute("""
SELECT u.user_id, h.emp_id, h.full_name, h.termination_date, u.account_status, u.last_login
FROM app_users_roles u
JOIN hr_terminations h ON u.emp_id = h.emp_id
WHERE u.account_status = 'Active' OR u.last_login > h.termination_date
""")
for r in cur.fetchall():
    print(r)

print("\n=== TEST 2: Vi phạm SoD (vừa có AP_Clerk vừa có AP_Approver) ===")
cur.execute("""
SELECT emp_id, COUNT(DISTINCT role_name) AS role_cnt, GROUP_CONCAT(role_name) AS roles
FROM app_users_roles
WHERE role_name IN ('AP_Clerk', 'AP_Approver') AND account_status = 'Active'
GROUP BY emp_id
HAVING COUNT(DISTINCT role_name) > 1
""")
for r in cur.fetchall():
    print(r)

print("\n=== TEST 3: Thay đổi thiếu phê duyệt / thiếu UAT / tự deploy ===")
cur.execute("""
SELECT change_id, release_date, developer_id, deployed_by, uat_signoff, status
FROM change_tickets
WHERE status != 'Approved' OR uat_signoff != 'Yes' OR developer_id = deployed_by
""")
for r in cur.fetchall():
    print(r)

conn.close()