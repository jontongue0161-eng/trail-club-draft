"""Suggest a club walk that fits the time you have."""
import csv

def load_walks(path="walks.csv"):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def main():
    minutes = int(input("How many minutes have you got? "))
    fits = [w for w in load_walks() if int(w["minutes"]) <= minutes]
    if not fits:
        print("Nothing that short yet. Try a longer slot.")
        return
    for walk in fits:
        print(f'{walk["name"]}: {walk["minutes"]} minutes, {walk["level"]}')

if __name__ == "__main__":
    main()
