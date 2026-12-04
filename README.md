# AI FastAPI Demo

Small FastAPI service that summarizes text with the OpenAI API.

## Prerequisites

- **Python 3.11+** (3.12 or 3.14 works; use the same version when creating the virtual environment)
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Project layout

```text
ai-fastapi-demo/
├── main.py           # FastAPI app and routes
├── requirements.txt
├── .env.example      # Copy to .env and fill in values
└── README.md
```

## Setup

### macOS

1. **Clone or open the project** and go to the folder:

   ```bash
   cd path/to/ai-fastapi-demo
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and set your key:

   ```env
   OPENAI_API_KEY=sk-your-key-here
   OPENAI_MODEL=gpt-4.1-mini
   ```

5. **Run the server:**

   ```bash
   uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```

6. **Open in the browser:**

   - API root: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### Windows

1. **Open the project folder** in Terminal (PowerShell) or Command Prompt:

   ```powershell
   cd path\to\ai-fastapi-demo
   ```

2. **Create and activate a virtual environment:**

   **PowerShell:**

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   If activation is blocked, run once (as Administrator may be required):

   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

   **Command Prompt (cmd):**

   ```cmd
   py -m venv .venv
   .venv\Scripts\activate.bat
   ```

3. **Install dependencies:**

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**

   **PowerShell:**

   ```powershell
   Copy-Item .env.example .env
   notepad .env
   ```

   **Command Prompt:**

   ```cmd
   copy .env.example .env
   notepad .env
   ```

   Set:

   ```env
   OPENAI_API_KEY=sk-your-key-here
   OPENAI_MODEL=gpt-4.1-mini
   ```

5. **Run the server:**

   ```powershell
   uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```

6. **Open in the browser:**

   - API root: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## API endpoints

| Method | Path              | Description                          |
|--------|-------------------|--------------------------------------|
| GET    | `/`               | Welcome message and app metadata     |
| GET    | `/health`         | Health check                         |
| POST   | `/api/summarize`  | Summarize text via OpenAI            |

### Example: summarize

**macOS / Linux (bash):**

```bash
curl -X POST "http://127.0.0.1:8000/api/summarize" \
  -H "Content-Type: application/json" \
  -d '{"text": "Your text here (at least 10 characters)."}'
```

**Windows (PowerShell):**

```powershell
curl.exe -X POST "http://127.0.0.1:8000/api/summarize" `
  -H "Content-Type: application/json" `
  -d "{\"text\": \"Your text here (at least 10 characters).\"}"
```

Example response:

```json
{
  "original_text": "...",
  "summary": "...",
  "reasoning": "..."
}
```

Request body rules (`text`): minimum 10 characters, maximum 1000.

## Troubleshooting

| Symptom | Likely cause | What to do |
|---------|----------------|------------|
| `RuntimeError: OPENAI_API_KEY is missing` on startup | No `.env` or empty key | Copy `.env.example` to `.env` and set `OPENAI_API_KEY` |
| `401` / “API key is invalid or expired” | Bad or expired OpenAI key | Create a new key on the OpenAI dashboard and update `.env`; restart uvicorn |
| `502` / “Invalid summary format” | Model output was not valid JSON | Retry; adjust `OPENAI_MODEL` if needed |
| `GET /json/version` → `404` | Not part of this app | Some tools (e.g. Chrome DevTools) probe that URL on localhost; safe to ignore |
| Port already in use | Another process on `8000` | Stop the other server or use `--port 8001` |

## Security notes

- Do **not** commit `.env` or API keys to git (`.env` is listed in `.gitignore`).
- Use `.env.example` only for variable names and non-secret defaults.

## License

Demo project — use and modify as you like.# ai-fastapi-demo
