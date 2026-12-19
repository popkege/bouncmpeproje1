def load_catalog(path):
    catalog = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            sec_id = parts[0]
            catalog[sec_id] = {
                "course": sec_id.split(".")[0],
                "credits": int(parts[1]),
                "quota": int(parts[2]),
                "hours": parse_hours(parts[3]),
                "prereqs": split_items(parts[4]),
            }
    return catalog


def load_students(path):
    students = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            sid = parts[0]
            students[sid] = {
                "completed": split_items(parts[1]),
                "max_credits": int(parts[2]),
            }
    return students


#ilk eklediğim yerler 1-3 bunun üstüne gelcek
DAYS = {
    "Mon": 0,
    "Tue": 1,
    "Wed": 2,
    "Thu": 3,
    "Fri": 4,
}


def to_min(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def split_items(val):
    if val == "-" or val == "":
        return []
    out = []
    for item in val.split(","):
        item = item.strip()
        if item:
            out.append(item)
    return out


def parse_hours(raw_hours):
    result = []
    if raw_hours == "-" or raw_hours == "":
        return result

    for part in raw_hours.split(","):
        part = part.strip()
        day, span = part.split(" ")
        start_s, end_s = span.split("-")
        result.append({
            "day": day,
            "start_str": start_s,
            "end_str": end_s,
            "start": to_min(start_s),
            "end": to_min(end_s),
        })
    return result

#2. eklediğim


def has_conflict(slot1, slot2):
    if slot1["day"] != slot2["day"]:
        return False
    if slot1["start"] < slot2["end"] and slot2["start"] < slot1["end"]:
        return True
    return False


def check_rules_for_add(student, target_sec, enrolled_secs, catalog):
    for sec_id in enrolled_secs:
        if catalog[sec_id]["course"] == target_sec["course"]:
            return "SAME_COURSE"

    if target_sec["course"] in student["completed"]:
        return "COMPLETED"

    for req in target_sec["prereqs"]:
        if req not in student["completed"]:
            return "PREREQ"

    for s1 in target_sec["hours"]:
        for sec_id in enrolled_secs:
            for s2 in catalog[sec_id]["hours"]:
                if has_conflict(s1, s2):
                    return "CONFLICT"

    total_credits = 0
    for sec_id in enrolled_secs:
        total_credits += catalog[sec_id]["credits"]

    if total_credits + target_sec["credits"] > student["max_credits"]:
        return "CREDIT_LIMIT"

    return None

#bundan sonrasına ekle




