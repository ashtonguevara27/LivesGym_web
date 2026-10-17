import secrets
import click
from flask import Flask
from config import Config
from extensions import csrf, db, login_manager
from models import Usuario
from routes import register_blueprints

@login_manager.user_loader
def load_user(user_id):
    try:
        return db.session.get(Usuario, int(user_id))
    except (TypeError, ValueError):
        return None

def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)
    if not app.config.get('SECRET_KEY'):
        if app.config.get('APP_ENV') == 'production':
            raise RuntimeError('Configura SECRET_KEY antes de iniciar en producción.')
        app.config['SECRET_KEY'] = secrets.token_hex(32)
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Inicia sesión para continuar.'
    csrf.init_app(app)
    register_blueprints(app)

    @app.cli.command('init-db')
    def init_db():
        db.create_all()
        click.echo('Base de datos inicializada.')

    @app.cli.command('create-admin')
    def create_admin():
        correo = click.prompt('Correo del administrador').strip().lower()
        nombre = click.prompt('Nombre del administrador').strip()
        password = click.prompt('Contraseña (mínimo 6 caracteres)', hide_input=True, confirmation_prompt=True)
        if not nombre or len(password) < 6:
            raise click.ClickException('Nombre y contraseña válida son obligatorios.')
        if db.session.scalar(db.select(Usuario.id).filter_by(correo=correo)) is not None:
            raise click.ClickException('Ese correo ya está registrado.')
        usuario = Usuario(nombre=nombre, correo=correo, rol='admin')
        usuario.set_password(password)
        db.session.add(usuario)
        db.session.commit()
        click.echo('Cuenta administradora creada.')
    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=app.config['DEBUG'])
