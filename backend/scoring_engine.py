from backend.llm_helper import ask_llm

def evaluate_answer(skill, question, answer):
    prompt = f"""
Skill: {skill}
Question: {question}
Candidate Answer: {answer}

Evaluate the answer on a scale of 1 to 10.

Return ONLY in this format:

Score: X/10
Feedback: short explanation
"""
    return ask_llm(prompt)
