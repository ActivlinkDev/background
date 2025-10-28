import time

import pytest

from celery_app import app as celery_app
from tasks import add


def test_add_runs_eagerly():
    # Run tasks synchronously for CI/local test: no Redis or worker needed.
    prev = celery_app.conf.task_always_eager
    celery_app.conf.task_always_eager = True
    try:
        res = add.delay(2, 3)
        assert res.get(timeout=5) == 5
    finally:
        celery_app.conf.task_always_eager = prev
