from datetime import datetime, date
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from .extensions import db, login_manager

class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(30), nullable=False, default="admin")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

class Unit(db.Model):
    __tablename__ = "units"

    id = db.Column(db.Integer, primary_key=True)
    block = db.Column(db.String(20), nullable=False)
    number = db.Column(db.String(20), nullable=False)
    fraction = db.Column(db.Float, nullable=False, default=1.0)
    parking_spots = db.Column(db.Integer, nullable=False, default=0)
    notes = db.Column(db.Text)

    residents = db.relationship(
        "Resident",
        back_populates="unit",
        cascade="all, delete-orphan"
    )
    fees = db.relationship(
        "Fee",
        back_populates="unit",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        db.UniqueConstraint("block", "number", name="uq_unit_block_number"),
    )

    @property
    def display_name(self):
        return f"Bloco {self.block} - Unidade {self.number}"

class Resident(db.Model):
    __tablename__ = "residents"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, index=True)
    cpf = db.Column(db.String(20), unique=True)
    phone = db.Column(db.String(30))
    email = db.Column(db.String(120))
    is_owner = db.Column(db.Boolean, nullable=False, default=False)
    active = db.Column(db.Boolean, nullable=False, default=True)

    unit_id = db.Column(db.Integer, db.ForeignKey("units.id"), nullable=False)
    unit = db.relationship("Unit", back_populates="residents")

class Fee(db.Model):
    __tablename__ = "fees"

    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(120), nullable=False)
    reference_month = db.Column(db.String(7), nullable=False, index=True)
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    paid_at = db.Column(db.Date)
    status = db.Column(db.String(20), nullable=False, default="PENDENTE")

    unit_id = db.Column(db.Integer, db.ForeignKey("units.id"), nullable=False)
    unit = db.relationship("Unit", back_populates="fees")

    def recalculate_status(self):
        if self.paid_at:
            self.status = "PAGO"
        elif self.due_date < date.today():
            self.status = "ATRASADO"
        else:
            self.status = "PENDENTE"

class Occurrence(db.Model):
    __tablename__ = "occurrences"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(140), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(60), nullable=False, default="GERAL")
    status = db.Column(db.String(30), nullable=False, default="ABERTA")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    resolved_at = db.Column(db.DateTime)

    unit_id = db.Column(db.Integer, db.ForeignKey("units.id"))
    unit = db.relationship("Unit")

class Visitor(db.Model):
    __tablename__ = "visitors"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    document = db.Column(db.String(40))
    vehicle_plate = db.Column(db.String(20))
    entry_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    exit_at = db.Column(db.DateTime)

    unit_id = db.Column(db.Integer, db.ForeignKey("units.id"), nullable=False)
    unit = db.relationship("Unit")
