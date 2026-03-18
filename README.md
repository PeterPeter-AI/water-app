# water-app

A tiny interactive CLI that uses the `groq` client and an LLM to act as "Captain Splashy,"
an over-the-top water-reminder assistant that responds with dramatic, humorous messages.

## Features
- Interactive, conversational CLI in `main.py`
- Uses `groq` to call an LLM for chat completions
- Loads secrets from a `.env` file via `python-dotenv`

## Requirements
- Python 3.14 or newer
- The project lists these dependencies in `pyproject.toml`:
	- `groq`
	- `anthropic` (optional depending on your provider)
	- `python-dotenv`

## Setup
1. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install runtime dependencies.

Option A — install with `pip`:

```bash
pip install groq anthropic python-dotenv
```

Option B — install with `uv` (your preferred tool). Example:

```bash
# add packages to the project and install
uv add groq anthropic python-dotenv
```

3. Create a `.env` file in the project root with the credentials your `groq` client needs. Example:

```
# Example keys (use provider-specific variable names)
GROQ_API_KEY=your_groq_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

## Usage
Run the interactive assistant:

```bash
python main.py
```

Type messages at the prompt. Type `quit` (case-insensitive) to exit.

## Notes & Safety
- `main.py` intentionally instructs the assistant to use an exaggerated, rude comedic persona. Expect dramatic and possibly offensive humor — this is for experimentation only.
- If you intend to use this in production or around end users, remove or tone down the system prompt in `main.py` and add moderation/content-filtering.

## Development
- The main entrypoint is `main.py`. Update `system_prompt` there to change the assistant's tone and behavior.

## Next steps
- Add a `requirements.txt` or configure `pyproject.toml` with build backend for editable installs.
- Add a short license and contribution guidelines if you plan to share the project.

