from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import login_required
from data import PLANES

public_bp = Blueprint('public', __name__)

@public_bp.route("/")
def home():
    return render_template("index.html")


@public_bp.route("/planes")
def planes():
    return render_template("planes.html", planes=PLANES)


@public_bp.route("/nosotros")
def nosotros():
    return render_template("nosotros.html")


@public_bp.route("/horarios")
def horarios():
    return render_template("horarios.html")


@public_bp.route("/galeria")
def galeria():
    return render_template("galeria.html")


@public_bp.route("/contacto", methods=["GET", "POST"])
def contacto():

    if request.method == "POST":
        flash("Este formulario de demostración no envía mensajes. Contáctanos por WhatsApp.", "error")
        return redirect(url_for("public.contacto"))

    return render_template("contacto.html")


# ============================================================
#   AUTENTICACIÓN
# ============================================================

@public_bp.route("/pago/<plan_id>")
@login_required
def pago(plan_id):

    plan = next((p for p in PLANES if p["id"] == plan_id), None)

    if plan is None:
        abort(404)

    return render_template("pago.html", plan=plan)


# ============================================================
#   BLOG
# ============================================================

