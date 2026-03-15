# Week 01 — Context Engineering

> Upgrade from basic prompting to production-grade context design.
> "Prompt Engineering is dead. Context Engineering is what matters." — 2026

## 🎯 Goal
Understand how to design context for LLMs the right way — what goes into system prompt, what into user message, what into tools, what into RAG.

## 📚 Theory (3 hours)

### 1. How LLMs actually process context
- Everything is tokens. Model sees ONE big string: system + history + user message
- Context window = working memory. When it's full — model forgets
- Attention: model pays more attention to beginning and end of context
- **Key insight for EM:** Bigger context ≠ better results. Structure matters more than size.

### 2. The 4 layers of context
```
┌─────────────────────────────────┐
│  SYSTEM PROMPT                  │  ← Who the model is, rules, output format
│  (identity + constraints)       │
├─────────────────────────────────┤
│  TOOLS / FUNCTIONS              │  ← What the model can do
│  (capabilities)                 │
├─────────────────────────────────┤
│  RETRIEVED CONTEXT (RAG)        │  ← What the model knows (from external)
│  (knowledge)                    │
├─────────────────────────────────┤
│  CONVERSATION HISTORY           │  ← What happened before
│  + USER MESSAGE                 │
└─────────────────────────────────┘
```

### 3. System Prompt Design Principles
- **Role first:** "You are a senior engineering manager reviewing PRs..."
- **Constraints explicit:** "Always respond in JSON. Never hallucinate file paths."
- **Output format:** Define exactly what you expect back
- **Few-shot examples:** 2-3 examples > 2 pages of instructions

### 4. Structured Output (JSON mode / Tool calling)
- Don't ask for JSON in prompt — use `response_format: json_object`
- Tool calling > JSON mode for complex structured output
- Always validate output with Pydantic or Zod before using

### 5. Why "Prompt Engineering" → "Context Engineering"
- Old: craft the perfect question
- New: design the entire information environment the model operates in
- Includes: what data to retrieve, what tools to expose, what history to keep

## 🔗 Resources

### Must read (2 hours)
- [Anthropic: System Prompts guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/system-prompts)
- [Simon Willison: "Prompt injection and context"](https://simonwillison.net/2025/context-engineering/)
- [Anthropic Cookbook: Tool use examples](https://github.com/anthropic-ai/anthropic-cookbook)

### Watch (1 hour)
- YouTube: "Context Engineering 2026" — search on YouTube

## 💻 Practice (7 hours)

### Exercise 1: System Prompt Audit (2h)
Take a prompt you already use in Claude Projects.
Rewrite it following the 4-layer model above.
Compare outputs — document differences in `practice/audit.md`

### Exercise 2: Structured Output (2h)
Build a small script that:
1. Takes a GitHub PR description as input
2. Returns structured JSON: `{ risk_level, key_changes[], questions_for_author[] }`
3. Uses Claude API with tool calling (not JSON mode)

See: `practice/pr_analyzer.py`

### Exercise 3: Context Window Experiment (3h)
Test how context position affects quality:
1. Put instructions at the START of system prompt → measure accuracy
2. Put same instructions at the END → measure accuracy
3. Split them (START + END) → measure accuracy
Document findings in `LEARNINGS.md`

## ✅ Done When
- [ ] Read all resources
- [ ] Completed 3 exercises
- [ ] Filled `LEARNINGS.md` with honest retrospective
- [ ] At least one insight that changed how you'll use Claude Projects going forward
