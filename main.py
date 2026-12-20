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
#3.part bundan sonra
    elif parts[0] == "ADD":
        sid = parts[1]
        sec = parts[2]
        if sid not in students:
            print("REJECT UNKNOWN_STUDENT")
        elif sec not in catalog:
            print("REJECT UNKNOWN_SECTION")
        elif sec in enrolled[sid]:
            print("REJECT ALREADY_ENROLLED")
        else:
            reason = rules.check_rules_for_add(students[sid], catalog[sec], enrolled[sid], catalog)
            if reason != None:
                print("REJECT " + reason)
            elif len(roster[sec]) >= catalog[sec]["quota"]:
                print("REJECT FULL")
            else:
                enrolled[sid].append(sec)
                roster[sec].append(sid)
                print("OK")
#4.part
    elif parts[0] == "DROP":
        sid = parts[1]
        sec = parts[2]
        if sid not in students:
            print("REJECT UNKNOWN_STUDENT")
        elif sec not in catalog:
            print("REJECT UNKNOWN_SECTION")
        elif sec not in enrolled[sid]:
            print("REJECT NOT_ENROLLED")
        else:
            enrolled[sid].remove(sec)
            roster[sec].remove(sid)
            print("OK")
#son part
    elif parts[0] == "SCHEDULE":
        sid = parts[1]
        if sid not in students:
            print("REJECT UNKNOWN_STUDENT")
        else:
            total_credits = 0
            lines = []
            for sec in enrolled[sid]:
                total_credits += catalog[sec]["credits"]
                for slot in catalog[sec]["hours"]:
                    text = slot["day"] + " " + slot["start_str"] + "-" + slot["end_str"] + " " + sec
                    lines.append([rules.DAYS[slot["day"]], slot["start"], text])
            lines.sort()
            print(str(len(enrolled[sid])) + " sections, " + str(total_credits) + " credits")
            for item in lines:
                print("  " + item[2])

f.close()


