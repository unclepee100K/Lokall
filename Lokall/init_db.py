from lokal import create_app
from lokal.models import db

app = create_app()
with app.app_context():
    db.create_all()
    print("Tables created successfully")
    print("Tables:", list(db.metadata.tables.keys()))
