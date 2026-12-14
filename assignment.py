import json
from math import floor

def parse_line(line):
    parts = line.strip("\n").split(',')

    if len(parts) != 2:
        raise ValueError("expected 2 values")
    
    name = parts[0].strip()
    hours_str = parts[1].strip()

    if not hours_str.isdigit():
        raise ValueError("hours must be a whole number")
    
    hours = int(hours_str)
    if hours < 1 or hours > 12:
        raise ValueError("hours must be from 1 to 12")

    return (name, hours)


def meals_earned(hours):
    return floor(hours / 4)


def load_totals(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)       
    except FileNotFoundError:
        return {}

totals = load_totals("totals.json")

lines = []
found = True

try:
    with open("today.csv", "r") as file:
        header = file.readline()
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_hours = 0
    errors = []

    for index, line in enumerate(lines, start=2):
        if line.strip() == '':
            continue
        try:
            volunteer, hours = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {index}: {error}")
        else:
            totals[volunteer] = totals.get(volunteer, 0) + hours
            today_hours += hours
            accepted += 1


    with open("errors.txt", "w") as file:
        for error in errors:
            file.write(f"{error}\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_hours} hours\n")


    print(f"Accepted shifts: {accepted}")
    print(f"Rejected shifts: {rejected}")
    print(f"Hours today: {today_hours}")
    print(f"Free meals earned: {meals_earned(today_hours)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for name, hours in totals.items():
            print(f"  {name}: {hours}")

        top_volunteer = None
        top_hours = 0
        for name, hours in totals.items():
            if hours > top_hours:
                top_hours = hours
                top_volunteer = name
        print(f"Top volunteer: {top_volunteer} ({top_hours} hours)")