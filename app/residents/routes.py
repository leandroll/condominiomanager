from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.extensions import db
from app.models import Resident, Unit

residents_bp = Blueprint("residents", __name__, url_prefix="/moradores")

@residents_bp.route("/")
@login_required
def list_residents():
    residents = Resident.query.order_by(Resident.name).all()
    return render_template("residents/list.html", residents=residents)

@residents_bp.route("/novo", methods=["GET", "POST"])
@login_required
def create_resident():
    units = Unit.query.order_by(Unit.block, Unit.number).all()

    if request.method == "POST":
        resident = Resident(
            name=request.form["name"].strip(),
            cpf=request.form.get("cpf", "").strip() or None,
            phone=request.form.get("phone", "").strip(),
            email=request.form.get("email", "").strip(),
            is_owner=bool(request.form.get("is_owner")),
            active=True,
            unit_id=int(request.form["unit_id"]),
        )
        db.session.add(resident)
        db.session.commit()
        flash("Morador cadastrado com sucesso.", "success")
        return redirect(url_for("residents.list_residents"))

    return render_template("residents/form.html", units=units)
