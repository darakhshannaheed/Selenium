import csv

def get_login_data():
    data = []
    with open("data/login_data.csv", newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append((row["username"], row["password"], row["expected"]))
    return data


# It will return
# [
#  ("Admin", "admin123", "dashboard"),
#  ("wrong", "wrong123", "Invalid"),
#  ...
# ]