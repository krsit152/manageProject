"""
简化的API序列化器
"""
from rest_framework import serializers
from .models import HOST,City,IDC,HostStatistic

class CitySerializer(serializers.ModelSerializer):
    """城市序列化器"""
    class Meta:
        model = City
        fields = '__all__'

class IDCSerializer(serializers.ModelSerializer):
    """机房序列化器"""
    class Meta:
        model = IDC
        fields = '__all__'

class HostSerializer(serializers.ModelSerializer):
    """主机序列化器"""
    class Meta:
        model = HOST
        fields = '__all__'
        extra_kwargs = {
            'root_password': {'write_only': True}  # 密码字段只写不读
        }

class HostStatisticSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True)
    idc_name = serializers.CharField(source='idc.name', read_only=True)

    class Meta:
        model = HostStatistic
        fields = '__all__'