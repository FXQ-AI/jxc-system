#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据库初始化脚本
创建所有表并插入默认管理员账号
"""

import sys
import os

# 添加项目目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models import db
from models.user import User
from models.product import Product
from datetime import datetime


def init_database():
    """初始化数据库"""
    print("正在初始化数据库...")
    
    app = create_app()
    
    with app.app_context():
        # 删除现有数据库（如需要重置）
        db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jxc.db')
        if os.path.exists(db_path):
            os.remove(db_path)
            print("已删除旧数据库")
        
        # 创建所有表
        db.create_all()
        print("✓ 数据库表创建成功")
        
        # 创建默认管理员
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User()
            admin.username = 'admin'
            admin.set_password('admin123')
            admin.is_admin = True
            admin.must_change_pwd = False
            db.session.add(admin)
            print("✓ 默认管理员账号创建成功")
            print("  用户名: admin")
            print("  密码: admin123")
        
        # 创建示例产品
        if Product.query.count() == 0:
            products = [
                {
                    'code': 'SP-{}'.format(datetime.utcnow().strftime('%Y%m%d')),
                    'name': '企业版软件',
                    'category': '软件产品',
                    'version': 'V2.0',
                    'spec': '标准版',
                    'unit': '套',
                    'purchase_price': 500,
                    'sale_price': 1999,
                    'min_stock': 10,
                    'current_stock': 50,
                    'status': '启用',
                    'remark': '示例产品'
                },
                {
                    'code': 'SP-{}'.format(datetime.utcnow().strftime('%Y%m%d')),
                    'name': '专业版软件',
                    'category': '软件产品',
                    'version': 'V1.5',
                    'spec': '专业版',
                    'unit': '套',
                    'purchase_price': 300,
                    'sale_price': 999,
                    'min_stock': 20,
                    'current_stock': 100,
                    'status': '启用',
                    'remark': '示例产品'
                },
                {
                    'code': 'SP-{}'.format(datetime.utcnow().strftime('%Y%m%d')),
                    'name': '硬件加密锁',
                    'category': '硬件产品',
                    'version': 'V1.0',
                    'spec': '标准版',
                    'unit': '个',
                    'purchase_price': 50,
                    'sale_price': 199,
                    'min_stock': 50,
                    'current_stock': 200,
                    'status': '启用',
                    'remark': '示例产品'
                }
            ]
            
            for i, p_data in enumerate(products):
                product = Product(**p_data)
                # 更新编号
                product.code = f'SP-{datetime.utcnow().strftime("%Y%m%d")}-{str(i+1).zfill(3)}'
                db.session.add(product)
            
            print("✓ 示例产品创建成功")
        
        db.session.commit()
        print("\n数据库初始化完成！")
        print("=" * 50)
        print("请访问 http://127.0.0.1:5000 登录系统")
        print("默认账号: admin / admin123")
        print("=" * 50)


if __name__ == '__main__':
    init_database()
