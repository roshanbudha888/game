import os
from celery import Celery
os.environ.setdefault('DJANDO_SETTINGS_MODULE', 'gaming_platform.settings')
app = Celery('gaming_platform')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
