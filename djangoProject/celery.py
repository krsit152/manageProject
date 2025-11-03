"""
Celery配置
"""
import os
from celery import Celery

# 设置Django的默认设置模块
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoProject.settings')

app = Celery('djangoProject')

# 从Django设置中读取配置
app.config_from_object('django.conf:settings', namespace='CELERY')

# 自动发现任务
app.autodiscover_tasks()

# 定时任务配置
app.conf.beat_schedule = {
    'update-passwords-every-8-hours': {
        'task': 'hosts.tasks.update_all_hosts_passwords',
        'schedule': 28800.0,  # 8小时
    },
    'generate-daily-statistics': {
        'task': 'hosts.tasks.generate_daily_statistics',
        'schedule': 86400.0,  # 24小时
    },
}