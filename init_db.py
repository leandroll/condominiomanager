from pathlib import Path

from app import create_app
from app.extensions import db
from app.models import User

app = create_app()

with app.app_context():
    # Creates all tables declared in app/models.py
    db.create_all()

    # Ensures a default admin user exists
    if not User.query.filter_by(username="admin").first():
        admin = User(username="admin", role="admin")
        admin.set_password("admin123")
        db.session.add(admin)
        db.session.commit()

    database_uri = app.config["SQLALCHEMY_DATABASE_URI"]

    print("Banco inicializado com sucesso.")
    print(f"URI do banco: {database_uri}")
    print("Tabelas criadas:")
    for table_name in sorted(db.metadata.tables.keys()):
        print(f" - {table_name}")
