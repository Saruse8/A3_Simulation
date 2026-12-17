# AI Job Interview Simulator

Mock interview for an entry-level business role involving AI, built for an "AI in accounting" course. It has two versions that share one question bank (56 questions: basic, intermediate, advanced).

## Web version (Streamlit + Gemini API)

Asks a basic question, waits, asks a harder one, waits, then gives feedback on both and offers the transcript for download.

```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your key"
streamlit run streamlit_app.py
```

The API key is read from the environment or from Streamlit secrets. It is never stored in this repository. The main model is `gemini-3.8-flash`; lighter models are used as a backup when it does not answer, and the transcript records which one graded.

## Project version (AGENTS.md + SKILL.md)

Open this folder in Claude Code and write `Start an interview`. About five minutes: 7 questions, one at a time, from basic to advanced, then feedback on strengths, knowledge gaps, incorrect answers and what to review. The transcript is saved to `interviews/`.

| File | Role |
|---|---|
| `AGENTS.md` | Says when to start the interview (`CLAUDE.md` points to it) |
| `.claude/skills/job-interview/SKILL.md` | Interview procedure and grading rules |
| `pick_questions.py` | Picks 2 basic, 3 intermediate and 2 advanced questions |
| `question-bank.md` | Questions with the points an answer must contain |
| `knowledge/` | Summaries of the course materials, used for grading |

## Knowledge base

Summaries of Andrej Karpathy's LLM video, the IBM Technology videos listed for the course, and Anthropic Academy's "AI Capabilities and Limitations" (reading pages, exercises and video captions). Each file links its source. The summaries of the Anthropic course (files 26-32) are shared under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), like the original. Full video transcripts are not included.

## How it was built and limitations

The summaries, question bank and code were drafted with an AI assistant (Claude Code). The summaries are based partly on automatic captions, and the question bank has not been fully checked by a person. Grading is done by a language model and can be wrong. The question bank, including the expected points, is public, so this is a practice tool and not a test.
