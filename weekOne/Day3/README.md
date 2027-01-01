# Day 3: Tokens
Course: Episode 4
File: `tkns.py`

## What a token is
A reusable chunk of text: a whole common word, part of a rare word, or punctuation. Each token has a number (ID) that the model works with. Splits differ between models.

- Letters would make inputs very long.
- Whole words would fail on new names, typos and invented words.

## Usage fields
| Field | Meaning |
|---|---|
| `prompt_tokens` | input sent |
| `completion_tokens` | output generated (includes hidden reasoning on reasoning models) |
| `total_tokens` | both together |
| `finish_reason` | `stop` = finished normally, `length` = cut off by the limit |

`max_completion_tokens` limits the output. It cuts the answer; it does not make the model write concisely.

## My experiment
`tkns.py` loops over three prompts of increasing size, sends each as a separate user message, and prints the token counts and finish reason.

Run it and fill in the real numbers:

| Prompt | prompt_tokens | completion_tokens | total_tokens | finish_reason |
|---|---|---|---|---|
| Hi! | | | | |
| Explain time travelling in detail | | | | |
| Write a 1000 word essay on AI Engineering | | | | |

**What I noticed:** 

## How it compares with EscalAI
- The app code I checked sets no token limit and does not log usage.
- Long system prompts (such as the action list in `groq_route`) are sent on every call and count as input tokens.
- Regex handles many messages in the waiting stage, and covers failures, without needing a model.
- The default model `openai/gpt-oss-120b` is a reasoning model, so a very small output limit can leave an empty answer.

**Possible improvement (not built yet):** log `usage` for each call and set a sensible output limit.

## Interview questions
**How would you reduce cost?** Shorter prompts, only the needed context, sensible output limits, and no model call where plain code works.

**Why is a bigger word sometimes cheaper?** Common words can be one token; rare ones split into several.
