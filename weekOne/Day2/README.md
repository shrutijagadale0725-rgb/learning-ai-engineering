# Day 2: System role and temperature
Course: Episode 3
File: `sys_temp.py`

## What my script does
`sys_temp.py` sends a system message making the model a brand manager that suggests a one-word name, then asks "suggest a name for my food company" with `temperature=2`, the highest setting, to get unusual names.

**Experiment:** run it 3 times at 0 and 3 times at 2, and record the names.

| Temperature | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| 0 | | | |
| 2 | | | |

## System role
A standing instruction telling the model its job, rules and output format.
```python
messages = [
    {"role": "system", "content": "You are a senior software architect."},
    {"role": "user", "content": "Review my login design."},
]
```
It guides the model but does not guarantee obedience (prompt injection is a risk), so output still needs checking in code.

## Temperature
Controls how random the choice of the next token is. On Groq the range is 0 to 2 and the **default is 1** (the video says 0).

- Low: consistent, good for routing and extraction.
- High: more varied, good for names and stories.
- It does not add knowledge, and 0 does not make an answer true.

## How it compares with EscalAI
| Call | What the system prompt does | Temperature |
|---|---|---|
| `groq_name` | extract a name, reply in JSON | 0 |
| `groq_route` | choose one action, reply in JSON | 0 |
| `groq_reply_kind` | classify the company's reply | 0 |
| `waiting_reply` | answer from case facts or call `advance_days` | 0 |
| `make_polisher` | rewrite the letter without changing facts | 0.2 |

**Validation around the prompts:** unknown actions and reply labels are rejected and regex takes over. A waiting-stage text answer with a number that is not a case fact is dropped. A polished letter that loses the order ID, amount or history lines is replaced by the original.

## Interview questions
**Why temperature 0 for routing?** The same message should lead to the same action.

**System vs user message?** System sets the rules; user gives the task.

**Do you trust the system prompt?** No, I validate the output in code.
