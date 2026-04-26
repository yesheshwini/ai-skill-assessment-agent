from backend.resource_recommender import recommend_resources

def generate_learning_plan(missing_skills):
    if not missing_skills:
        return "No major skill gaps found."

    plan = []
    for skill in missing_skills:
        resources = recommend_resources(skill)
        plan.append({
            "skill": skill,
            "duration": "2 Weeks",
            "resources": resources
        })

    return plan
