from django.db import models


class City(models.Model):
    """城市模型"""
    name = models.CharField(max_length=100, unique=True, verbose_name="城市名称")
    code = models.CharField(max_length=10, unique=True, verbose_name="城市代码")

    class Meta:
        verbose_name = "城市"
        verbose_name_plural = "城市"

    def __str__(self):
        return self.name

class IDC(models.Model):
    """机房模型"""
    name = models.CharField(max_length=100, unique=True, verbose_name="机房名称")
    city = models.ForeignKey(City, on_delete=models.CASCADE, verbose_name="所在城市")
    address = models.CharField(max_length=200, verbose_name="机房地址")

    class Meta:
        verbose_name = "机房"
        verbose_name_plural = "机房"
        unique_together = ['name', 'city'] # 联合唯一

    def __str__(self):
        return f"{self.city.name}-{self.name}"

class HOST(models.Model):
    """主机模型"""
    """主机模型"""
    STATUS_CHOICES = [
        ('active', '运行中'),
        ('inactive', '已停机'),
        ('maintenance', '维护中'),
    ]

    # 定义字段
    hostname = models.CharField(max_length=100, unique=True, verbose_name="主机名")
    ip_address = models.GenericIPAddressField(unique=True, verbose_name="IP地址")
    city = models.ForeignKey(City, on_delete=models.CASCADE, verbose_name="所在城市")
    idc = models.ForeignKey(IDC, on_delete=models.CASCADE, verbose_name="所在机房")
    root_password = models.CharField(max_length=255, verbose_name="root密码")
    last_password_change = models.DateTimeField(auto_now=True, verbose_name="最后密码修改时间")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name="状态")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "主机"
        verbose_name_plural = "主机"

    def __str__(self):
        return self.hostname


class HostStatistic(models.Model):
    """主机统计模型"""
    date = models.DateField(verbose_name="统计日期")
    city = models.ForeignKey(City, on_delete=models.CASCADE, verbose_name="城市")
    idc = models.ForeignKey(IDC, on_delete=models.CASCADE, verbose_name="机房")
    host_count = models.IntegerField(default=0, verbose_name="主机数量")

    class Meta:
        verbose_name = "主机统计"
        verbose_name_plural = "主机统计"
        unique_together = ['date', 'city', 'idc']  # 每天每个城市每个机房一条记录

    def __str__(self):
        return f"{self.date} {self.city.name}-{self.idc.name}: {self.host_count}"

