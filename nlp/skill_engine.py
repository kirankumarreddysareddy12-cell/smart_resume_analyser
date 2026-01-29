def load_skills():
    with open("data/skills.txt") as f:
        return [s.strip().lower() for s in f]

def extract_skills(text):
    skills = load_skills()
    found = [s for s in skills if s in text]
    return list(set(found))
