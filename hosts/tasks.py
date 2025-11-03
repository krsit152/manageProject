from celery import shared_task
from django.utils import timezone
from .models import HOST,HostStatistic
from .utils import generate_random_password,encrypt_password
from django.db.models import Count

@shared_task
def update_all_hosts_password():

    # ORM 查询
    hosts = HOST.objects.filter(status='active')
    updated_count = 0
    for host in hosts:
        try:
            # 生成新密码并加密
            new_password = generate_random_password()
            host.root_password = encrypt_password(new_password)
            host.last_password_change = timezone.now()
            host.save()
            updated_count += 1
        except Exception as e:
            # 记录错误日志，但继续处理其他主机
            print(f"更新主机 {host.hostname} 密码失败: {e}")

    return f"成功更新 {updated_count} 台主机的密码"


@shared_task
def generate_daily_statistics():
    """
    定时任务：每天00:00统计主机数量
    """
    today = timezone.now().date()
    created_count = 0

    # 按城市和机房分组统计主机数量
    stats = HostStatistic.objects.filter(status='active').values(
        'city', 'idc'
    ).annotate(host_count=Count('id'))

    for stat in stats:
        # 创建或更新统计记录
        HostStatistic.objects.update_or_create(
            date=today,
            city_id=stat['city'],
            idc_id=stat['idc'],
            defaults={'host_count': stat['host_count']}
        )
        created_count += 1

    return f"生成 {created_count} 条统计记录"
