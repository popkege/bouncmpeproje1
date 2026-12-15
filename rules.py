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
