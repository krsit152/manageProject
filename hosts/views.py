"""
简化的API视图 - 只包含增删改查和Ping检测
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import City, IDC, HOST,HostStatistic
from .serializers import CitySerializer, IDCSerializer, HostSerializer,HostStatisticSerializer
from .utils import ping_host


class CityViewSet(viewsets.ModelViewSet):
    """
    城市管理API
    基础CRUD操作：列表、详情、创建、更新、删除
    """
    queryset = City.objects.all().order_by('name')
    serializer_class = CitySerializer


class IDCViewSet(viewsets.ModelViewSet):
    """
    机房管理API
    基础CRUD操作：列表、详情、创建、更新、删除
    """
    queryset = IDC.objects.all().order_by('city__name', 'name')
    serializer_class = IDCSerializer


class HostViewSet(viewsets.ModelViewSet):
    """
    主机管理API
    基础CRUD操作：列表、详情、创建、更新、删除
    """
    queryset = HOST.objects.all().order_by('hostname')
    serializer_class = HostSerializer

    @action(detail=True, methods=['get'])
    def ping(self, request, pk=None):
        """
        Ping检测接口
        GET /api/hosts/{id}/ping/
        """
        host = self.get_object()

        try:
            # 调用ping工具函数检测主机可达性
            is_reachable = ping_host(host.ip_address)

            return Response({
                'host_id': host.id,
                'hostname': host.hostname,
                'ip_address': host.ip_address,
                'reachable': is_reachable,
                'message': f'主机 {host.hostname} ({host.ip_address}) 当前{"可达" if is_reachable else "不可达"}'
            })
        except Exception as e:
            return Response({
                'host_id': host.id,
                'hostname': host.hostname,
                'ip_address': host.ip_address,
                'reachable': False,
                'error': f'Ping检测失败: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class HostStatisticViewSet(viewsets.ModelViewSet):
    """
    主机统计API：支持列表、详情、创建、更新、删除
    查询示例：
    - /api/host-statistics/ → 全部统计
    - /api/host-statistics/?date=2025-04-05 → 按日期查询
    - /api/host-statistics/?city=1 → 按城市ID过滤
    """
    queryset = HostStatistic.objects.all().order_by('-date')
    serializer_class = HostStatisticSerializer

    def get_queryset(self):
        """支持按日期、城市、机房过滤"""
        queryset = HostStatistic.objects.all()

        # 过滤参数
        date = self.request.query_params.get('date')
        city_id = self.request.query_params.get('city')
        idc_id = self.request.query_params.get('idc')

        if date:
            queryset = queryset.filter(date=date)
        if city_id:
            queryset = queryset.filter(city_id=city_id)
        if idc_id:
            queryset = queryset.filter(idc_id=idc_id)

        return queryset