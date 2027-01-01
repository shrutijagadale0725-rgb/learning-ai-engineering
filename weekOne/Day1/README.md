# Day 1: My first LLM call
Course: Free AI Engineer Course (Padho with Pratyush), Episode 2 (Episode 1 was setup)
File: `Hello_llm.py`

## What I learned
- **Virtual environment:** keeps each project's packages separate, so upgrading one project does not break another.
- **API key:** works like a password for the API. It lives in `.env` or an environment variable, never in code or Git.
- **Client:** the object in my code that sends requests to Groq using the key.
- **Model:** I must give its exact ID.
- **Messages:** a list where each item has a `role` (`system`, `user`, `assistant`) and `content`.
- **Context:** the API does not remember earlier calls. To continue a chat, the history is sent again.

## What my script does
`Hello_llm.py` loads `GROQ_API_KEY` with `load_dotenv()`, stops with a `ValueError` if it is missing, creates a Groq client, sends one user message to `openai/gpt-oss-120b` ("Do you know who is Jeon Jungkook?") and prints the reply.

```python
msg = {"role": role, "content": prompt}
response = client.chat.completions.create(model=model, messages=[msg])
print(response.choices[0].message.content)
```

## How it compares with EscalAI
| Idea | My Day 1 practice | EscalAI (EscalationAI repo) |
|---|---|---|
| Environment | one per day folder | `.venv` for the project |
| API key | `.env` | `GROQ_API_KEY` from the real environment (its `.env` loader in the app is for notifications) |
| Calling Groq | `groq` Python SDK | direct HTTP POST with `httpx` |
| Messages | user message | `system` + `user` |
| Memory | none | case state saved with LangGraph + SQLite |
| Missing key | raises `ValueError` | carries on with regex / templates |
| If the call fails | script errors | falls back to regex / templates |

## Interview questions
**What happens in an LLM call?** The client sends the model name and messages with an API key. The model generates a reply, which comes back with details such as token usage.

**Why does EscalAI work without a key?** The Groq parts are optional. Deterministic regex and templates handle the work instead.
