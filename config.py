import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'jxc-system-secret-key-2024'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jxc.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # 分页配置
    PER_PAGE = 15
    
    # 系统配置
    SYSTEM_NAME = '轻量化进销存管理系统'
    SYSTEM_VERSION = 'v1.0'
