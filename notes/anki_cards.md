# Anki cards — sprint deck

Append cards in this format. Each block becomes one Anki card via the import script (Day 2 deliverable).

Format rule: bold **Q:** on its own line, then bold **A:** on its own line. Separate cards with a blank line. Use `---` between days.

---

## Day 0 — Setup
**Q:** Where is the Anthropic API key stored, and why is it gitignored?
**A:** In `.env` at the project root. Gitignored to prevent leaking credentials to GitHub — never commit secrets.

**Q:** Which model ID points to Claude Opus 4.8 in the Anthropic SDK?
**A:** `claude-opus-4-8`.

**Q:** What does the model selection rule of thumb say for FDE work in 2026?
**A:** Opus 4.8 when errors cost money. Gemini 3.5 Flash for everything else. DeepSeek V4-Pro when token cost dominates.

---
