import csv

with open("accounts.csv", "r") as file:
    reader = csv.DictReader(file)
    next(reader)

    for row in reader:
        print(row["username"])
