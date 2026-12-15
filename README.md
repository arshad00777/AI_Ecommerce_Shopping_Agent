# ShopAgent AI
Runnable MVP, not a production marketplace. Python 3.11+ and Node 20+ recommended.

## Windows VS Code
Open this folder. In terminal 1:
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:JWT_SECRET = "local-development-secret-change-me"
$env:ADMIN_EMAIL = "admin@example.com"
$env:ADMIN_PASSWORD = "ChangeMe123!"
python -m uvicorn backend.main:app --reload
```
Terminal 2 (same folder):
```
npm --prefix frontend install
npm run dev
```
Open http://localhost:5173. API docs: http://localhost:8000/docs. Register customer/seller or use configured admin. Admin credentials are seeded only on first creation. Optional OpenAI: set $env:OPENAI_API_KEY before starting backend. The .env.example is a reference, not automatically loaded.

## Vercel
Push folder to GitHub, import into Vercel, select Other, build npm run build, output frontend/dist. Set DATABASE_URL to a persistent PostgreSQL connection (Neon/Supabase), JWT_SECRET to a strong random value, ADMIN_EMAIL and ADMIN_PASSWORD; optionally OPENAI_API_KEY. Deploy. SQLite is local only. Vercel routing is provided but not tested on a live account. If Python function discovery/routing fails, deploy FastAPI separately and proxy /api to that host.

## Scope
Implemented: customer/seller registration, admin seed, JWT, password hashing, catalog, seller product creation, customer cart/wishlist, demo checkout with stock update, order history, reviews/rating summary, demo comparison, saved price targets checked when dashboard loads, catalog ranking and optional LLM explanation. No actual money charged. No external retailer API access. Advanced features are described below; seller inventory and aggregate analytics are available. No production security audit or end-to-end testing has been performed. Do not expose demo credentials publicly.

## Advanced version
Open Advanced in the navigation. Voice uses browser speech recognition (Chrome/Edge, microphone permission). Image search uses OpenAI vision to generate a catalog query, not CLIP. LangGraph runs retrieval and recommendation nodes with LangChain RunnableLambda and FAISS hashed text vectors. MCP is a separate local stdio server: `python -m mcp_server.server`. It exposes read-only tools; the website does not call MCP directly.

Retailer and delivery feed URLs must be your own authorized partner adapters accepting GET q or awb and bearer authentication, returning JSON. These are not direct Amazon/Flipkart or courier SDKs. Without configuration retailer prices are demo and shipping is manual. Razorpay supports order creation and captured-payment signature verification; use TEST keys only until inventory reservation, cart reconciliation, webhook recovery, refunds and fulfillment are implemented. Verified payments create orders for manual review, do not decrement inventory or clear cart. Do not use live keys in this prototype.

Set CRON_SECRET and deploy the daily Vercel cron, or locally call `/api/advanced/cron` with Authorization: Bearer <secret>. Notifications are deduplicated; optional SMTP email is best effort. Price forecast requires three actual seller price updates; fraud assessment requires ten historical orders and is experimental. Analytics includes demo orders. No trained production models are provided.

The additional native ML dependencies may exceed Vercel function bundle limits; if so deploy the Python backend on Render/Railway and proxy /api to it from Vercel. Full dependency installation and cloud deployment have not been verified. Use environment variables in the terminal or Vercel; .env.example is documentation, not automatically loaded. 

Modular edition: run npm run dev from root after npm --prefix frontend install. Some helper modules are extension points; external feeds require your own authorized adapter. Use test Razorpay credentials only. CSV files are sample data; database seeds its own catalog.
