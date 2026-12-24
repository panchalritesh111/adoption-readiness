# AI Adoption Readiness Assessment

Project #9 of 10 in the EB-1-related AI / business / agentic AI / automation
series. It scores an organisation's readiness to adopt AI across five
dimensions — leadership & strategy, data, people & skills, process &
operations, and governance & risk — from a small JSON questionnaire, then
reports the weakest dimensions first with one concrete next step for each.

This is the leadership side of AI adoption: the same theme as the author's
PhD research in AI & Leadership, turned into a tool a manager can run in
two minutes before committing budget to an AI pilot.

## Run it

```bash
python3 readiness.py examples/sample_answers.json --org "Example Energy Co"
```

Each dimension takes a list of answers scored 0–5. No installs needed —
Python 3 standard library only (see requirements.txt). The sample answers
are fictional.

## Honest by design

- It scores **only the answers supplied** — a missing dimension means no
  overall score, never a guessed one.
- It makes **no benchmark claim** against other organisations; the bands
  ("Foundations first", "Ready for a focused pilot", …) describe the
  answers given, nothing more.
- Out-of-range answers are rejected with an error instead of being
  silently clamped.
