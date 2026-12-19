# 1. part eklendi
import sys
import rules

catalog_file = sys.argv[1]
students_file = sys.argv[2]
commands_file = sys.argv[3]

catalog = {}
f = open(catalog_file, encoding='utf-8')

for line in f:
    line = line.strip()
    if line == "":
        continue
    parts = line.split(";")
    catalog[parts[0]] = {
        "course": parts[0].split(".")[0],
        "credits": int(parts[1]),
        "quota": int(parts[2]),
        "hours": rules.parse_hours(parts[3]),
        "prereqs": rules.split_items(parts[4]),
    }
f.close()

students = {}
f = open(students_file, encoding='utf-8')
for line in f:
    line = line.strip()
    if line == "":
        continue
    parts = line.split(";")
    sid = parts[0]
    students[sid] = {
        "completed": rules.split_items(parts[1]),
        "max_credits": int(parts[2]),
    }
f.close()
# 2. part

enrolled = {}
for sid in students:
    enrolled[sid] = []

roster = {}
for sec in catalog:
    roster[sec] = []

f = open(commands_file, encoding='utf-8')
for line in f:
    parts = line.split()
    if parts[0] == "ROSTER":
        sec = parts[1]
        if sec not in catalog:
            print("REJECT UNKNOWN_SECTION")
        else:
            print(str(len(roster[sec])) + "/" + str(catalog[sec]["quota"]) + " enrolled")
            for sid in roster[sec]:
                print("  " + sid)
f.close()
#3.part bundan sonra
