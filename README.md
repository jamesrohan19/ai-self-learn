# AI Sprint — Jun 17 to Jul 30, 2026

44 days. 7+ projects. Personal AI Assistant v1 by end.

**Sources of truth:**
- Plan + day-by-day schedule: `CLAUDE.md` (read by Claude Code every session)
- State + progress ticks: Notion → "🚀 6-Week AI Sprint Tracker (Jun 17 – Jul 30, 2026)"
- Life-reset briefing: `Claude_Project_Instructions_v2.md` (pasted into claude.ai → Project Settings)

## Setup (Day 0 — tonight, Jun 16)

Files are already scaffolded. Finish setup on your Mac:

```bash
cd ~/Documents/LockIn/Study/fde
git init
git add .
git commit -m "Day 0: sprint repo scaffold"

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install anthropic pydantic instructor python-dotenv

cp .env.example .env
# Now edit .env and paste your real Anthropic API key

python verify_setup.py
```

Expected:
```
Model response: SETUP IS OK
✅ Auth works. Opus 4.8 reachable. Ready for Day 1 tomorrow 7:50 AM.
```

Then if Claude Code isn't installed:
```bash
npm install -g @anthropic-ai/claude-code
claude --version
```

## Day 1 (Wed Jun 17, 7:50 AM)

```bash
cd ~/Documents/LockIn/Study/fde
source .venv/bin/activate
claude
```

Paste in Claude Code:
```
Day 1 check-in
Gym: [what you did]
Sprint: Week 1 of 6, Day 1
Yesterday: N/A (sprint starts today)
```

## Structure

- `CLAUDE.md` — context loaded by Claude Code every session
- `weekN/` — daily work for sprint week N (D1–D44)
- `experiments/` — Monthly AI Deep Dive hands-on
- `notes/` — reading notes, decision docs, distillations, Anki card source
- `.env` — your Anthropic API key (NEVER commit; gitignored)
