from routes.auth import auth_bp
from routes.blog import blog_bp
from routes.public import public_bp

def register_blueprints(app):
    app.register_blueprint(public_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(blog_bp)
