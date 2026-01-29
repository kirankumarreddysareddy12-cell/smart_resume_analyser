def calculate_score(skills_found):
    if not skills_found:
        return 10
    return min(100, len(skills_found) * 8)
