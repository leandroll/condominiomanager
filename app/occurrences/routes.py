from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.extensions import db
from app.models import Occurrence, Unit

occurrences_bp = Blueprint("occurrences", __name__, url_prefix="/ocorrencias")

@occurrences_bp.route("/")
@login_required
def list_occurrences():
    occurrences = Occurrence.query.order_by(Occurrence.created_at.desc()).all()
    return render_template("occurrences/list.html", occurrences=occurrences)

@occurrences_bp.route("/nova", methods=["GET", "POST"])
@login_required
def create_occurrence():
    units = Unit.query.order_by(Unit.block, Unit.number).all()

    if request.method == "POST":
        occurrence = Occurrence(
            title=request.form["title"].strip(),
            description=request.form["description"].strip(),
            category=request.form["category"].strip(),
            unit_id=int(request.form["unit_id"]) if request.form.get("unit_id") else None,
        )
        db.session.add(occurrence)
        db.session.commit()
        flash("Ocorrência registrada.", "success")
        return redirect(url_for("occurrences.list_occurrences"))

    return render_template("occurrences/form.html", units=units)

@occurrences_bp.route("/<int:occurrence_id>/resolver", methods=["POST"])
@login_required
def resolve_occurrence(occurrence_id):
    occurrence = db.get_or_404(Occurrence, occurrence_id)
    occurrence.status = "RESOLVIDA"
    occurrence.resolved_at = datetime.utcnow()
    db.session.commit()
    flash("Ocorrência marcada como resolvida.", "success")
    return redirect(url_for("occurrences.list_occurrences"))
