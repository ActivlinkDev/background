# Celery + Redis (background)

This directory contains a lightweight Celery configuration that uses Redis as broker and result backend.

Quick-start (Windows dev with local Redis via Docker):

1. Start Redis with Docker (requires Docker installed):

```powershell
docker compose -f docker-compose.yml up -d
```

2. Set the URL in PowerShell for the current session (default is localhost):

```powershell
$env:REDIS_URL = "redis://localhost:6379/0"
```

3. Run a worker (on Windows use `--pool=solo`):

```powershell
celery -A celery_app worker --loglevel=info --pool=solo
```

4. Run beat in a separate terminal to schedule periodic tasks:

```powershell
celery -A celery_app beat --loglevel=info
```

Notes:
- If you use Railway-managed Redis the connection string may start with `rediss://`. The code sets relaxed TLS options for quick testing but you should provide CA certs in production.
- For local quick tests without running Redis, the included pytest smoke-test runs tasks eagerly (no broker) so it doesn't require Redis.

Railway deployment notes
-----------------------

1) Plugin & env var
	- In your Railway project add the Redis plugin (Plugins -> Redis).
	- Railway will provide a connection string (for example `REDIS_URL`). Copy it.
	- In each Railway service (worker, beat, web/flower) go to Settings -> Variables and add `REDIS_URL` with the copied value.

	Important: Railway sometimes shows an internal-only hostname (e.g. `redis.railway.internal`). Those internal hostnames are reachable from services inside the Railway network but are not reachable from your local machine. Use the public connection string Railway provides or run your tests from a Railway service/shell.

2) Service start commands
	- Create separate Railway services for the worker and beat processes. Use these start commands:
	  - Worker: `celery -A celery_app worker --loglevel=info`
	  - Beat: `celery -A celery_app beat --loglevel=info`
	  - Flower (optional, web UI): `flower --broker=$REDIS_URL --port=$PORT --address=0.0.0.0`

3) Testing on Railway
	- Use the Railway console to open a shell in your deployed service and run the `scripts/enqueue_test.py` script (example below) so the script runs inside Railway and can reach the internal Redis host.

Local quick test using your Railway URL (if it is reachable from your machine)
---------------------------------------------------------------------
In PowerShell (only if the URL is reachable from your network):

```powershell
$env:REDIS_URL = "<paste-your-redis-url-here>"
python scripts\enqueue_test.py
```

Security note
-------------
- Do NOT commit real credentials or secrets to this repository. Use Railway environment variables or a secrets manager. If you accidentally commit a secret, rotate it immediately in Railway.
