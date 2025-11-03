"""
自定义中间件 - 统计请求耗时
"""
import time
import logging

logger = logging.getLogger(__name__)


class RequestTimingMiddleware:
    """
    请求耗时统计中间件
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # 记录请求开始时间
        start_time = time.time()

        # 处理请求
        response = self.get_response(request)

        # 计算耗时
        duration = time.time() - start_time

        # 记录日志
        logger.info(f"请求 {request.method} {request.path} 耗时: {duration:.3f}秒")

        # 在响应头中添加耗时信息
        response['X-Response-Time'] = f'{duration:.3f}s'

        return response