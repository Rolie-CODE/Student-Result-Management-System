import json

student = {}

def save_data():
    with open("student_data.json", "w") as file:
        json.dump(student, file, indent=4)

def load_data():
    global student
    with open("student_data.json", "r") as file:
        student = json.load(file)
    