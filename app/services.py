from decimal import Decimal
from datetime import date
from .extensions import db
from .models import User, Fee

def ensure_admin_user():
    if User.query.count() == 0:
        admin = User(username="admin", role="admin")
        admin.set_password("admin123")
        db.session.add(admin)
        db.session.commit()

def refresh_fee_statuses():
    changed = False
    for fee in Fee.query.filter(Fee.paid_at.is_(None)).all():
        previous = fee.status
        fee.recalculate_status()
        if fee.status != previous:
            changed = True
    if changed:
        db.session.commit()

def money(value):
    value = Decimal(value or 0)
    formatted = f"{value:,.2f}"
    return "R$ " + formatted.replace(",", "X").replace(".", ",").replace("X", ".")
