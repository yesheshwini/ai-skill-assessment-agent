import pdfplumber
import re
from backend.jd_parser import COMMON_SKILLS

def extract_text_from_pdf(uploaded_file):
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
    return text

def extract_skills_from_resume(resume_text):
    found_skills = []
    for skill in COMMON_SKILLS:
        if re.search(rf"\b{re.escape(skill)}\b", resume_text, re.IGNORECASE):
            found_skills.append(skill)
    return list(set(found_skills))
