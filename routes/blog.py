from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import login_required
from extensions import db
from models import Publicacion
from security import admin_required
from services import slugify

blog_bp = Blueprint('blog', __name__)

@blog_bp.route("/blog")
def blog():

    publicaciones = db.session.scalars(db.select(Publicacion).order_by(Publicacion.fecha.desc())).all()
    return render_template("blog.html", publicaciones=publicaciones)


@blog_bp.route("/blog/<slug>")
def blog_detalle(slug):

    publicacion = db.session.scalar(db.select(Publicacion).filter_by(slug=slug))

    if publicacion is None:
        abort(404)

    return render_template("blog_detalle.html", publicacion=publicacion)


@blog_bp.route("/admin/blog")
@login_required
@admin_required
def admin_blog():

    publicaciones = db.session.scalars(db.select(Publicacion).order_by(Publicacion.fecha.desc())).all()
    return render_template("admin_blog.html", publicaciones=publicaciones)


@blog_bp.route("/admin/blog/nuevo", methods=["GET", "POST"])
@login_required
@admin_required
def admin_blog_nuevo():

    if request.method == "POST":

        titulo = request.form.get("titulo", "").strip()
        resumen = request.form.get("resumen", "").strip()
        contenido = request.form.get("contenido", "").strip()

        if not titulo or not contenido:
            flash("Título y contenido son obligatorios.", "error")
            return render_template("admin_blog_form.html", publicacion=None)

        slug_base = slugify(titulo)
        slug = slug_base
        contador = 1

        while db.session.scalar(db.select(Publicacion).filter_by(slug=slug)):
            contador += 1
            slug = f"{slug_base}-{contador}"

        publicacion = Publicacion(
            titulo=titulo, slug=slug, resumen=resumen, contenido=contenido
        )

        db.session.add(publicacion)
        db.session.commit()

        flash("Publicación creada.", "success")
        return redirect(url_for("blog.admin_blog"))

    return render_template("admin_blog_form.html", publicacion=None)


@blog_bp.route("/admin/blog/editar/<int:publicacion_id>", methods=["GET", "POST"])
@login_required
@admin_required
def admin_blog_editar(publicacion_id):

    publicacion = db.get_or_404(Publicacion, publicacion_id)

    if request.method == "POST":

        publicacion.titulo = request.form.get("titulo", "").strip()
        publicacion.resumen = request.form.get("resumen", "").strip()
        publicacion.contenido = request.form.get("contenido", "").strip()

        db.session.commit()

        flash("Publicación actualizada.", "success")
        return redirect(url_for("blog.admin_blog"))

    return render_template("admin_blog_form.html", publicacion=publicacion)


@blog_bp.route("/admin/blog/eliminar/<int:publicacion_id>", methods=["POST"])
@login_required
@admin_required
def admin_blog_eliminar(publicacion_id):

    publicacion = db.get_or_404(Publicacion, publicacion_id)

    db.session.delete(publicacion)
    db.session.commit()

    flash("Publicación eliminada.", "success")
    return redirect(url_for("blog.admin_blog"))


# ============================================================
#   EJECUCIÓN
# ============================================================

