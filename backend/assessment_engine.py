def generate_questions(skills):
    questions = {}
    for skill in skills:
        questions[skill] = (
            f"Explain your practical experience with {skill}. "
            f"Can you share one real project example?"
        )
    return questions
