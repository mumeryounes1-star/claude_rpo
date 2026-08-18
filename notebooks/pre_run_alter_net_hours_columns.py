# =========================================
# STANDALONE PRE-RUN SCRIPT
# Adds net_hours, net_hours_hhmm, net_hrs_status columns to the
# Attendance_Processed_Datamart table if they do not already exist.
#
# Safe to run any number of times (idempotent — only adds a column
# if it's missing). Does not touch any existing column or data.
# Run this once before the updated main notebook if you want the
# schema change verified/applied separately first. If you skip this,
# the main notebook's own DDL cell (cell 6) will add these columns
# automatically on its next run anyway.
# =========================================

TARGET_TABLE = "TAEF_Silver_Lakehouse.apic_dw.Attendance_Processed_Datamart"

existing_cols = [c.lower() for c in spark.table(TARGET_TABLE).columns]
print(f"Existing columns on {TARGET_TABLE}: {len(existing_cols)}")

new_columns = [
    ("net_hours", "DOUBLE"),
    ("net_hours_hhmm", "STRING"),
    ("net_hrs_status", "STRING"),
]

for col_name, col_type in new_columns:
    if col_name not in existing_cols:
        spark.sql(f"ALTER TABLE {TARGET_TABLE} ADD COLUMNS ({col_name} {col_type})")
        print(f"Added missing column: {col_name} ({col_type})")
    else:
        print(f"Column already present, skipped: {col_name}")

# Verify
final_cols = [c.lower() for c in spark.table(TARGET_TABLE).columns]
for col_name, _ in new_columns:
    status = "OK" if col_name in final_cols else "MISSING"
    print(f"Verify {col_name}: {status}")
