import random
import string
import subprocess
import platform
from cryptography.fernet import Fernet
from django.conf import settings

def generate_random_password(length=16):
    """
    生成随机密码
    :param length: 默认密码长嘟
    :return: 生成的随机密码
    """

    password = string.ascii_letters + string.digits + '!@#$%^&*'
    password = ''.join(random.choice(password) for i in range(length))
    return  password

# sss = generate_random_password()

def ping_host(ip_address):
    """
    Ping检测主机可达性
    Args:
        ip_address: 目标IP地址
    Returns:
        bool: 是否可达
    """
    try:
        # 根据操作系统选择ping参数
        param = "-n" if platform.system().lower() == "windows" else "-c"

        # 执行ping命令，发送3个包
        command = ["ping", param, "3", ip_address]

        # 设置超时时间为10秒
        result = subprocess.run(command, capture_output=True, timeout=10)
        return result.returncode == 0

    except Exception as e:
        print(f"错误: {e}")
        return False

def encrypt_password(password):
    """
    加密密码
    Args:
        password: 明文密码
    Returns:
        str: 加密后的密码
    """
    f = Fernet(settings.ENCRYPTION_KEY.encode())
    return f.encrypt(password.encode()).decode()

def decrypt_password(encrypted_password):
    """
    解密密码
    Args:
        encrypted_password: 加密的密码
    Returns:
        str: 解密后的明文密码
    """
    f = Fernet(settings.ENCRYPTION_KEY.encode())
    return f.decrypt(encrypted_password.encode()).decode()