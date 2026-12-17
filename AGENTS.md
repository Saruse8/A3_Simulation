# AI Job Interview Simulator

This project is an oral-exam practice tool presented as a job interview for an AI-related role. The candidate is a student preparing for the exam.

## When to start
If the user asks to start, begin or practise an interview (in any language, e.g. "Start an interview", "Začni pohovor"), follow `.claude/skills/job-interview/SKILL.md` exactly. Tools that do not load skills automatically: open that file and follow it.

## Project layout
- `knowledge/` – summaries of the course materials; the source of truth for grading
- `question-bank.md` – questions with required points; never show it to the candidate
- `transcripts/` – full video captions, local only; use to double-check if present
- `pick_questions.py` – picks the questions for one interview
- `interviews/` – one saved transcript per interview
- `streamlit_app.py` – web version (two questions, then Gemini feedback)
