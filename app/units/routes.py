from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.extensions import db
from app.models import Unit

units_bp = Blueprint("units", __name__, url_prefix="/unidades")

@units_bp.route("/")
@login_required
def list_units():
    units = Unit.query.order_by(Unit.block, Unit.number).all()
    return render_template("units/list.html", units=units)

@units_bp.route("/nova", methods=["GET", "POST"])
@login_required
def create_unit():
    if request.method == "POST":
        block = request.form["block"].strip()
        number = request.form["number"].strip()

        if Unit.query.filter_by(block=block, number=number).first():
            flash("Essa unidade já existe.", "warning")
            return redirect(url_for("units.create_unit"))

        unit = Unit(
            block=block,
            number=number,
            fraction=float(request.form.get("fraction") or 1),
            parking_spots=int(request.form.get("parking_spots") or 0),
            notes=request.form.get("notes", "").strip(),
        )
        db.session.add(unit)
        db.session.commit()
        flash("Unidade cadastrada com sucesso.", "success")
        return redirect(url_for("units.list_units"))

    return render_template("units/form.html")

@units_bp.route("/<int:unit_id>/excluir", methods=["POST"])
@login_required
def delete_unit(unit_id):
    unit = db.get_or_404(Unit, unit_id)
    db.session.delete(unit)
    db.session.commit()
    flash("Unidade excluída.", "success")
    return redirect(url_for("units.list_units"))
