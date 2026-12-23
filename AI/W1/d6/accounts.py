import csv

with open("accounts.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)  
    for row in reader:
        attempts = int(row[1])
        print(attempts)