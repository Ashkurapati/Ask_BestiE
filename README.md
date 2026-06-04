# Ask-BestiE

An intelligent Slack bot that routes employees to the right Jira Service Management (JSM) portal based on their support questions so no one has to dig through a list of portals to find the right form.

## How It Works

1. An employee sends a message or mentions the bot in Slack
2. The bot understands the intent using a Databricks LLM (RAG pipeline)
3. It responds with a formatted card containing the correct JSM portal link and request form
4. If Databricks is unavailable, it falls back to a local vector search over the knowledge base, the bot never goes dark

## Architecture

```
Slack Event
    │
    ▼
Flask App (slack_bot.py)
    │
    ├── Primary:  Databricks LLM endpoint (RAG + LLaMA)
    │
    └── Fallback: Local vector search (sentence-transformers over Excel knowledge base)
```

## Project Structure

```
ask-bestiE/
├── app/
│   ├── slack_bot.py       # Flask app — handles Slack events and renders responses
│   ├── rag.py             # Local vector store (fallback search)
│   ├── dbx_client.py      # Databricks LLM client (primary search)
│   ├── config.py          # Environment variable management
│   └── __init__.py
├── db/
│   └── seed/
│       └── help_docs.xlsx # Knowledge base — JSM portals and request form URLs
├── tools/
│   └── generate_help_csv.py
├── ask bestie notebook.py # Databricks RAG pipeline notebook
├── requirements.txt
└── .env                   # Local only — never committed
```

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/Ashkurapati/Ask_BestiE.git
cd Ask_BestiE
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the root directory:

```env
# Slack
SLACK_BOT_TOKEN=xoxb-your-token
SLACK_SIGNING_SECRET=your-signing-secret

# Databricks
DATABRICKS_HOST=https://your-workspace.cloud.databricks.com
DATABRICKS_TOKEN=your-databricks-token
PHI3_ENDPOINT=/serving-endpoints/ask_bestie_endpoint/invocations

# Search backend: 'local' or 'databricks'
SEARCH_BACKEND=local

# Security — comma-separated allowed link prefixes
ALLOWED_LINK_PREFIXES=https://yourcompany.atlassian.net

# App
PORT=3000

# Dev only — skip Slack signature verification
SKIP_SLACK_SIGNATURE_VERIFY=false
```

### 4. Add the knowledge base

Place your `help_docs.xlsx` file in `db/seed/`. The file should have these columns:

| Column | Description |
|---|---|
| Service Name | Name of the support service |
| Description | What the service covers |
| Portal URL | Link to the JSM portal |
| Request Type | Name of the specific request form |
| Request Description | What the form is for |
| Request URL | Direct link to the request form |

### 5. Run the app

```bash
gunicorn "app:create_app()" --bind 0.0.0.0:3000
```

## Slack App Configuration

Your Slack app needs the following:

- **Bot Token Scopes:** `app_mentions:read`, `chat:write`, `channels:history`
- **Event Subscriptions:** Subscribe to `app_mention` and `message.channels`
- **Request URL:** Point to your deployed app at `https://your-domain/slack/events`

## Key Design Decisions

- **Hybrid search** — Databricks LLM is the primary path for rich, context-aware answers. The local vector search fallback ensures the bot keeps working even if the cloud service is down.
- **Excel knowledge base** — Chosen deliberately so the IT/ops team can update portal links and add new services without touching code or doing a deployment.
- **Slack signature verification** — All incoming requests are verified against the Slack signing secret to prevent spoofed events.
- **Event deduplication** — Slack retries events on timeout; the bot tracks event IDs to avoid sending duplicate replies.

## Tech Stack

- **Python 3 / Flask** — Web framework
- **Gunicorn** — Production WSGI server
- **slack_sdk** — Slack API client
- **sentence-transformers** — Local embeddings for fallback vector search
- **Databricks SDK + LangChain** — Cloud LLM and vector search (primary)
- **pandas / openpyxl** — Excel knowledge base ingestion

## License

MIT
