# 1. part eklendi
import sys
import rules

catalog_file = sys.argv[1]
students_file = sys.argv[2]
commands_file = sys.argv[3]

catalog = {}
f = open(commands_file, encoding='utf-8')

for line in f:
    line = line.strip()
    if line == "":
        continue
    parts = line.split()
    if parts[0] == "ADD":
        print("Ekleme isteği:", parts[1], "->", parts[2])
    elif parts[0] == "DROP":
        print("Bırakma isteği:", parts[1], "->", parts[2])
    elif parts[0] == "SCHEDULE":
        print("Program istendi:", parts[1])
    elif parts[0] == "ROSTER":
        print("Liste istendi:", parts[1])
f.close()