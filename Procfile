worker: celery -A celery_app worker --loglevel=info
beat: celery -A celery_app beat --loglevel=info
flower: flower --broker=$REDIS_URL --port=$PORT --address=0.0.0.0
