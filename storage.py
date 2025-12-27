import json
import os

FILE_NAME = "incidents.json"

def load_incidents():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_incidents(incidents):
    with open(FILE_NAME, "w") as file:
        json.dump(incidents, file, indent=4)
