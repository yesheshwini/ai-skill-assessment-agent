# AI-Powered Skill Assessment & Personalized Learning Plan Agent

## Problem Statement

A resume tells what a candidate claims to know — but not how well they actually know it.

This project solves that problem by taking:

- A Job Description (JD)
- A Candidate Resume (PDF)

and intelligently performing:

- Skill extraction
- Skill gap analysis
- AI-generated skill assessment questions
- AI-based answer evaluation
- Personalized learning plan generation

The system helps recruiters, hiring managers, and L&D teams assess real candidate proficiency instead of relying only on resume claims.

## Features

- Resume Parsing
- Job Description Skill Extraction
- Skill Gap Analysis
- AI Skill Assessment
- AI Answer Evaluation
- Personalized Learning Plan

## Tech Stack

- Streamlit
- Python
- Google Gemini API (google-genai)
- pdfplumber
- python-dotenv

## Setup

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Create `.env` file:

```env
GEMINI_API_KEY=AIzaSyCwXkhbJ5q9oVBjlFY-xoOyyINL8X9elUI
```

## Author

Yesheshwini T  
LinkedIn: https://www.linkedin.com/in/yesheshwini-t/

GitHub:https://github.com/yesheshwini/

