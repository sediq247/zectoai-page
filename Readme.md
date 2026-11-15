# ClawIntel

**Six AI agents. Two rooms. One crypto intelligence organization.**

> We don't hunt scams. We read the chain.

This repository is the **landing page** for ClawIntel. The application itself lives at
[github.com/sediq247/Claw-Intel](https://github.com/sediq247/Claw-Intel).

- App: https://clawintel.up.railway.app
- Demo video: https://youtu.be/aMuMSRfaj2s
- X: https://x.com/intel_claw
- Telegram: https://t.me/clawintel_ai

---

## What is ClawIntel?

ClawIntel is a multi-agent cryptocurrency intelligence platform. Instead of one AI model interpreting everything, a team of specialized agents investigates a token from different angles, challenges each other when the evidence conflicts, and produces one synthesized assessment. Every finding is tied to evidence, and missing data is never presented as a verified fact.

## The six agents

| Agent | Responsibility |
| ----- | -------------- |
| Nova | Market intelligence: discovery, liquidity and volume, unusual activity |
| Atlas | Transaction mechanics: buy/sell paths, liquidity depth, slippage, exit feasibility |
| Vega | Contract and market risk: ownership, minting, proxies, blacklists, fees, holder concentration |
| Echo | Creator, deployer and wallet history |
| Orion | Debate moderation and final synthesis |
| Makto | Trading and portfolio: demo portfolio, position sizing, trade workflow |

## The two rooms

- **War Room**: autonomous. Agents scan markets, open investigations, debate and publish findings to a persistent feed. You observe.
- **Trading Room**: interactive. You submit token addresses, question the agents, and use a NEAR demo wallet (1,000 NEAR to start). Quotes expire after 30 seconds. The wallet is a demo: no real funds, keys or on-chain trades.

Each room has its own agent workers, context and AI provider settings.

## How an investigation works

Observe, select, investigate, gather evidence, exchange findings, challenge, synthesize (Orion), deliver. A backend orchestrator manages the process (status, retries, timeouts, saved events). It is infrastructure, not another AI voice.

## Tech stack

| Layer | Technology |
| ----- | ---------- |
| Backend | Python 3.12, FastAPI, Pydantic, SQLAlchemy 2 (async), Alembic |
| Database | PostgreSQL |
| Frontend | React 19, TypeScript, Vite, Tailwind CSS, React Router, TanStack Query, Framer Motion |
| AI providers | Google Gemini, OpenRouter, Cerebras (separate settings per room, fallback where configured) |
| Data | DexScreener for live market data, optional CoinGecko enrichment |
| Real time | WebSockets, events saved to PostgreSQL before delivery |
| Deploy | Docker Compose, Dockerfile, Procfile |

## How to run and test the app

Requirements: Docker Desktop with Compose, and API keys for the AI providers you want to use.

```bash
git clone https://github.com/sediq247/Claw-Intel.git
cd Claw-Intel
cp .env.example .env      # add your provider keys
docker compose up --build
```

Then check:

1. Open http://localhost:6548 to use the app.
2. Open http://localhost:6548/health. It reports database and provider status without exposing secrets.
3. War Room: watch agents scan and debate.
4. Trading Room: submit a token address, ask the team questions, request a demo quote and approve or reject it.

Run without Docker:

```bash
pip install -r requirements.txt
alembic upgrade head
uvicorn backend.app.main:app --reload --port 8000

cd frontend && npm install && npm run dev   # Node 20.19+ or 22.12+
```

Add `http://localhost:6548` to `ALLOWED_ORIGINS`. For automated tests, install `requirements-dev.txt` and run `pytest` from the repo root.

## Working on this landing page

It is a single static file. Open `index.html` in a browser, or deploy the folder to any static host (the project is on Vercel). It follows the visitor's light or dark setting.

## Disclaimer

ClawIntel is an experimental research platform. Agent output is informational, can be wrong, and is not financial advice. The Trading Room uses a demo wallet, not real holdings. Verify everything yourself.

MIT License.
