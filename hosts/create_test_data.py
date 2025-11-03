import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoProject.settings')
django.setup()

from hosts.models import City, IDC, HOST
import random


def create_test_data():
    """创建测试数据"""

    # 清空现有数据（可选）
    HOST.objects.all().delete()
    IDC.objects.all().delete()
    City.objects.all().delete()

    # 创建城市
    cities_data = [
        {'name': '北京', 'code': 'BJ'},
        {'name': '上海', 'code': 'SH'},
        {'name': '深圳', 'code': 'SZ'},
        {'name': '广州', 'code': 'GZ'},
    ]

    cities = {}
    for city_data in cities_data:
        city = City.objects.create(**city_data)
        cities[city.code] = city
        print(f'创建城市: {city.name}')

    # 创建机房
    idcs_data = [
        {'name': '北京机房A', 'city': cities['BJ'], 'address': '北京市海淀区中关村'},
        {'name': '北京机房B', 'city': cities['BJ'], 'address': '北京市朝阳区望京'},
        {'name': '上海机房A', 'city': cities['SH'], 'address': '上海市浦东新区张江'},
        {'name': '深圳机房A', 'city': cities['SZ'], 'address': '深圳市南山区科技园'},
        {'name': '广州机房A', 'city': cities['GZ'], 'address': '广州市天河区珠江新城'},
    ]

    idcs = {}
    for i, idc_data in enumerate(idcs_data):
        idc = IDC.objects.create(**idc_data)
        idcs[i] = idc
        print(f'创建机房: {idc.city.name}-{idc.name}')

    # 创建主机
    host_statuses = ['active', 'active', 'active', 'inactive', 'maintenance']

    hosts_data = []
    for i in range(20):  # 创建20台测试主机
        city_code = random.choice(list(cities.keys()))
        city = cities[city_code]
        # 选择该城市的机房
        city_idcs = [idc for idc in idcs.values() if idc.city == city]
        idc = random.choice(city_idcs) if city_idcs else list(idcs.values())[0]

        host_data = {
            'hostname': f'server-{city_code}-{i + 1:03d}',
            'ip_address': f'192.168.{random.randint(1, 254)}.{random.randint(1, 254)}',
            'city': city,
            'idc': idc,
            'root_password': f'password{i + 1}',
            'status': random.choice(host_statuses),
        }
        hosts_data.append(host_data)

    # 确保IP地址唯一
    used_ips = set()
    for host_data in hosts_data:
        while host_data['ip_address'] in used_ips:
            host_data['ip_address'] = f'192.168.{random.randint(1, 254)}.{random.randint(1, 254)}'
        used_ips.add(host_data['ip_address'])

    # 创建主机
    for host_data in hosts_data:
        try:
            host = HOST.objects.create(**host_data)
            print(f'创建主机: {host.hostname} ({host.ip_address}) - {host.city.name}')
        except Exception as e:
            print(f'创建主机失败: {host_data["hostname"]}, 错误: {e}')

    print(f'\n测试数据创建完成!')
    print(f'城市: {City.objects.count()}个')
    print(f'机房: {IDC.objects.count()}个')
    print(f'主机: {HOST.objects.count()}台')


if __name__ == '__main__':
    create_test_data()