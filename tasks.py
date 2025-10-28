from celery_app import app


@app.task(bind=True, acks_late=True)
def add(self, x, y):
    """Example task that adds two numbers."""
    return x + y


@app.task(bind=True)
def periodic_heartbeat(self, message="hi"):
    """Lightweight periodic task used to verify beat dispatches."""
    print(f"[heartbeat] {message}")
    return {"status": "ok", "message": message}
from celery_app import app
import time

@app.task(bind=True, acks_late=True)
def add(self, x, y):
    return x + y

@app.task(bind=True)
def periodic_heartbeat(self, message="hi"):
    # lightweight task to verify scheduler
    print(f"[heartbeat] {message}")
    return {"status": "ok", "message": message}