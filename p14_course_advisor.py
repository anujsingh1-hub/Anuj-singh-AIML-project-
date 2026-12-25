COURSES = {
    "Machine Learning": {"math", "python", "data"},
    "Web Development": {"javascript", "design", "html"},
    "Cyber Security": {"networking", "linux", "security"},
    "Data Analytics": {"data", "statistics", "excel"},
}

def recommend(interests):
    scores = {c: len(tags & interests) for c, tags in COURSES.items()}
    return sorted((c for c in scores if scores[c]), key=scores.get, reverse=True)

text = input("Interests/skills (comma separated): ")
result = recommend({w.strip().lower() for w in text.split(",")})
print("Recommended:", ", ".join(result) or "No match found")
