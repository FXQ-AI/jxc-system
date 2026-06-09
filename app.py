from flask import Flask, render_template
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from models import db
from models.user import User
from routes import register_blueprints
import os

login_manager = LoginManager()


def create_app():
    app = Flask(__name__)
    
    # 加载配置
    app.config.from_object('config.Config')
    
    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = '请先登录'
    login_manager.login_message_category = 'warning'
    
    # CSRF保护
    CSRFProtect(app)
    
    # 注册蓝图
    register_blueprints(app)
    
    # 用户加载器
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # 模板上下文处理器
    @app.context_processor
    def inject_config():
        from flask import current_app
        return {
            'config': current_app.config
        }
    
    # 错误处理
    @app.errorhandler(404)
    def not_found(e):
        return render_template('base.html'), 404
    
    @app.errorhandler(500)
    def server_error(e):
        return render_template('base.html'), 500
    
    return app


if __name__ == '__main__':
    app = create_app()
    
    # 确保数据库存在
    with app.app_context():
        db.create_all()
    
    # 启动应用
    print("=" * 50)
    print("  进销存管理系统启动中...")
    print("  访问地址: http://127.0.0.1:5000")
    print("  默认账号: admin / admin123")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
