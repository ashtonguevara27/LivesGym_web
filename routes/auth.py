from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from extensions import db
from models import Usuario
from security import is_safe_redirect

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/registro", methods=["GET", "POST"])
def registro():

    if current_user.is_authenticated:
        return redirect(url_for("auth.mi_cuenta"))

    if request.method == "POST":

        nombre = request.form.get("nombre", "").strip()
        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")

        if not nombre or not correo or not password:
            flash("Completa todos los campos.", "error")
            return render_template("registro.html")

        if len(password) < 6:
            flash("La contraseña debe tener al menos 6 caracteres.", "error")
            return render_template("registro.html")

        if Usuario.query.filter_by(correo=correo).first():
            flash("Ese correo ya está registrado.", "error")
            return render_template("registro.html")

        nuevo_usuario = Usuario(nombre=nombre, correo=correo)
        nuevo_usuario.set_password(password)

        db.session.add(nuevo_usuario)
        db.session.commit()

        login_user(nuevo_usuario)

        flash("Cuenta creada. ¡Bienvenido a Lives Gym!", "success")
        return redirect(url_for("auth.mi_cuenta"))

    return render_template("registro.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("auth.mi_cuenta"))

    if request.method == "POST":

        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")

        usuario = Usuario.query.filter_by(correo=correo).first()

        if usuario and usuario.check_password(password):

            login_user(usuario)

            siguiente = request.args.get("next")
            if is_safe_redirect(siguiente):
                return redirect(siguiente)
            return redirect(url_for("auth.mi_cuenta"))

        flash("Correo o contraseña incorrectos.", "error")

    return render_template("login.html")


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()
    return redirect(url_for("public.home"))


@auth_bp.route("/mi-cuenta")
@login_required
def mi_cuenta():
    return render_template("mi_cuenta.html")


# ============================================================
#   CHECKOUT DE PLANES (placeholder, sin pasarela todavía)
# ============================================================

