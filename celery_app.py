import os
import ssl
from celery import Celery

# Read REDIS_URL from env. Example values:
# redis://localhost:6379/0
# rediss://:<pass>@host:port/0
REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")

broker_url = REDIS_URL
result_backend = REDIS_URL

app = Celery("background", broker=broker_url, backend=result_backend)

# If using TLS (rediss://) set basic ssl options. For quick testing we disable
# cert verification; in production provide CA certs and set cert_reqs=ssl.CERT_REQUIRED.
if broker_url.startswith("rediss://"):
    app.conf.broker_transport_options = {
        "ssl": {"cert_reqs": ssl.CERT_NONE}
    }

app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
)

# Example periodic schedule (every 60 seconds)
app.conf.beat_schedule = {
    "periodic-heartbeat": {
        "task": "tasks.periodic_heartbeat",
        "schedule": 60.0,
        "args": ("heartbeat",),
    }
}

if __name__ == "__main__":
    print("Celery app module. Use 'celery -A celery_app worker' to run a worker.")
import os
from celery import Celery
from kombu.utils.url import urlparse

# Read REDIS_URL from env. Example values:
# redis://localhost:6379/0
# rediss://:<pass>@host:port/0
REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")

# Use the first path segment as db number if provided; Celery accepts full URL
broker_url = REDIS_URL
result_backend = REDIS_URL

app = Celery("myapp", broker=broker_url, backend=result_backend)

# If using TLS (rediss://) and Python kombu needs ssl args, set BROKER_TRANSPORT_OPTIONS
if broker_url.startswith("rediss://"):
    # For strict TLS verify you can omit cert_reqs or set accordingly.
    app.conf.broker_transport_options = {
        "ssl": {"cert_reqs": False}
    }

# Common Celery config
app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
)

# Example periodic schedule (runs every minute)
app.conf.beat_schedule = {
    "periodic-print-every-minute": {
        "task": "tasks.periodic_heartbeat",
        "schedule": 60.0,
        "args": ("hello from beat",),
    },
}