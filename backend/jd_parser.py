COMMON_SKILLS = [
    "Python",
    "SQL",
    "Power BI",
    "Excel",
    "Machine Learning",
    "AWS",
    "Azure",
    "Tableau",
    "Statistics",
    "Pandas",
    "NumPy",
    "Data Visualization",
    "ETL",
    "Spark",
    "NLP"
]

def extract_skills_from_jd(job_description):
    found_skills = []
    jd_lower = job_description.lower()
    for skill in COMMON_SKILLS:
        if skill.lower() in jd_lower:
            found_skills.append(skill)
    return list(set(found_skills))
