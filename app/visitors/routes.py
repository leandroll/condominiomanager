from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.extensions import db
from app.models import Visitor, Unit

visitors_bp = Blueprint("visitors", __name__, url_prefix="/visitantes")

@visitors_bp.route("/")
@login_required
def list_visitors():
    visitors = Visitor.query.order_by(Visitor.entry_at.desc()).all()
    return render_template("visitors/list.html", visitors=visitors)

@visitors_bp.route("/entrada", methods=["GET", "POST"])
@login_required
def visitor_entry():
    units = Unit.query.order_by(Unit.block, Unit.number).all()

    if request.method == "POST":
        visitor = Visitor(
            name=request.form["name"].strip(),
            document=request.form.get("document", "").strip(),
            vehicle_plate=request.form.get("vehicle_plate", "").strip().upper(),
            unit_id=int(request.form["unit_id"]),
        )
        db.session.add(visitor)
        db.session.commit()
        flash("Entrada registrada.", "success")
        return redirect(url_for("visitors.list_visitors"))

    return render_template("visitors/form.html", units=units)

@visitors_bp.route("/<int:visitor_id>/saida", methods=["POST"])
@login_required
def visitor_exit(visitor_id):
    visitor = db.get_or_404(Visitor, visitor_id)
    visitor.exit_at = datetime.utcnow()
    db.session.commit()
    flash("Saída registrada.", "success")
    return redirect(url_for("visitors.list_visitors"))
