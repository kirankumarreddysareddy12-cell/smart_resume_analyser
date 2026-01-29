import json

def load_courses():
    with open("data/courses.json") as f:
        return json.load(f)

def recommend(skills):
    courses = load_courses()
    suggestions = []

    for skill in skills:
        if skill in courses:
            suggestions.extend(courses[skill])

    return list(set(suggestions))
