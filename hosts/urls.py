from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# 使用DRF的路由器自动生成API路由
router = DefaultRouter()
router.register(r'cities', views.CityViewSet)
router.register(r'idcs', views.IDCViewSet)
router.register(r'hosts', views.HostViewSet)
router.register(r'host-statistics', views.HostStatisticViewSet)
urlpatterns = [
    path('api/', include(router.urls)),
]