from decimal import Decimal
from flask import Blueprint, render_template
from flask_login import login_required
from sqlalchemy import func
from app.models import Unit, Resident, Fee, Occurrence, Visitor
from app.extensions import db
from app.services import refresh_fee_statuses, money

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/")
@login_required
def index():
    refresh_fee_statuses()

    units = Unit.query.count()
    residents = Resident.query.filter_by(active=True).count()
    open_occurrences = Occurrence.query.filter_by(status="ABERTA").count()
    visitors_inside = Visitor.query.filter(Visitor.exit_at.is_(None)).count()

    pending_total = (
        db.session.query(func.coalesce(func.sum(Fee.amount), 0))
        .filter(Fee.status.in_(["PENDENTE", "ATRASADO"]))
        .scalar()
    )

    late_fees = Fee.query.filter_by(status="ATRASADO").count()

    recent_occurrences = (
        Occurrence.query
        .order_by(Occurrence.created_at.desc())
        .limit(5)
        .all()
    )

    return render_template(
        "dashboard/index.html",
        units=units,
        residents=residents,
        open_occurrences=open_occurrences,
        visitors_inside=visitors_inside,
        pending_total=money(Decimal(pending_total)),
        late_fees=late_fees,
        recent_occurrences=recent_occurrences,
    )
