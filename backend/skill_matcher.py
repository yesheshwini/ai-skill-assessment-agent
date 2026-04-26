def match_skills(jd_skills, resume_skills):
    matched = list(set(jd_skills) & set(resume_skills))
    missing = list(set(jd_skills) - set(resume_skills))

    adjacent_map = {
        "AWS": "Cloud Fundamentals",
        "Machine Learning": "Statistics",
        "Spark": "Big Data Basics",
        "NLP": "Python + ML Basics"
    }

    adjacent = []
    for skill in missing:
        if skill in adjacent_map:
            adjacent.append({skill: adjacent_map[skill]})

    return matched, missing, adjacent
