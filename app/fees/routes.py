from datetime import datetime, date
from decimal import Decimal
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.extensions import db
from app.models import Fee, Unit
from app.services import refresh_fee_statuses, money

fees_bp = Blueprint("fees", __name__, url_prefix="/financeiro")

@fees_bp.route("/")
@login_required
def list_fees():
    refresh_fee_statuses()
    fees = Fee.query.order_by(Fee.due_date.desc()).all()
    return render_template("fees/list.html", fees=fees, money=money)

@fees_bp.route("/nova", methods=["GET", "POST"])
@login_required
def create_fee():
    units = Unit.query.order_by(Unit.block, Unit.number).all()

    if request.method == "POST":
        fee = Fee(
            description=request.form["description"].strip(),
            reference_month=request.form["reference_month"],
            amount=Decimal(request.form["amount"].replace(",", ".")),
            due_date=datetime.strptime(request.form["due_date"], "%Y-%m-%d").date(),
            unit_id=int(request.form["unit_id"]),
        )
        fee.recalculate_status()
        db.session.add(fee)
        db.session.commit()
        flash("Cobrança cadastrada com sucesso.", "success")
        return redirect(url_for("fees.list_fees"))

    return render_template("fees/form.html", units=units)

@fees_bp.route("/<int:fee_id>/pagar", methods=["POST"])
@login_required
def pay_fee(fee_id):
    fee = db.get_or_404(Fee, fee_id)
    fee.paid_at = date.today()
    fee.recalculate_status()
    db.session.commit()
    flash("Pagamento registrado.", "success")
    return redirect(url_for("fees.list_fees"))
