import streamlit as st

from backend.jd_parser import extract_skills_from_jd
from backend.resume_parser import extract_text_from_pdf, extract_skills_from_resume
from backend.skill_matcher import match_skills
from backend.assessment_engine import generate_questions
from backend.scoring_engine import evaluate_answer
from backend.learning_plan import generate_learning_plan

st.set_page_config(
    page_title="AI-Powered Skill Assessment Agent",
    layout="wide"
)

st.title("AI-Powered Skill Assessment & Personalized Learning Plan Agent")

st.write(
    "Upload a resume, paste a Job Description, assess skill gaps, "
    "and generate a personalized AI learning plan."
)

job_description = st.text_area(
    "Paste Job Description Here",
    height=250
)

uploaded_resume = st.file_uploader(
    "Upload Resume (PDF Only)",
    type=["pdf"]
)

if job_description and uploaded_resume:

    resume_text = extract_text_from_pdf(uploaded_resume)

    jd_skills = extract_skills_from_jd(job_description)
    resume_skills = extract_skills_from_resume(resume_text)

    matched, missing, adjacent = match_skills(
        jd_skills,
        resume_skills
    )

    st.subheader("Required Skills from JD")
    st.write(jd_skills)

    st.subheader("Candidate Skills from Resume")
    st.write(resume_skills)

    st.subheader("Matched Skills")
    st.write(matched)

    st.subheader("Missing Skills")
    st.write(missing)

    st.subheader("Adjacent Skills")
    st.write(adjacent)

    if matched:
        st.subheader("AI Skill Assessment Questions")

        questions = generate_questions(matched)

        for skill, question in questions.items():
            st.markdown(f"### {skill}")
            st.write(question)

            st.text_area(
                f"Your answer for {skill}",
                key=skill,
                height=150
            )

        if st.button("Generate AI Assessment"):
            st.subheader("AI Assessment Results")

            answered_any = False

            for skill, question in questions.items():
                answer = st.session_state.get(skill, "")

                if answer.strip():
                    answered_any = True

                    result = evaluate_answer(
                        skill,
                        question,
                        answer
                    )

                    st.markdown(f"### {skill}")
                    st.write(result)

            if not answered_any:
                st.warning(
                    "Please answer at least one question before generating assessment."
                )

            st.subheader("Personalized Learning Plan")

            learning_plan = generate_learning_plan(missing)

            if isinstance(learning_plan, str):
                st.write(learning_plan)
            else:
                for item in learning_plan:
                    st.markdown(f"### {item['skill']}")
                    st.write(f"Estimated Time: {item['duration']}")
                    st.write("Resources:")
                    for resource in item["resources"]:
                        st.write(f"- {resource}")

    else:
        st.warning("No matched skills found between JD and Resume.")

else:
    st.info("Please paste Job Description and upload Resume PDF to begin.")
