from lokal import create_app
from lokal.models import db, User, Product

app = create_app()
with app.app_context():
    user = User.query.first()
    if user:
        p = Product(
            title='Test Solar Panel',
            description='Great condition',
            category='Solar',
            price_usd=50,
            condition='New',
            seller_id=user.id
        )
        db.session.add(p)
        db.session.commit()
        print('Sample product added')
    else:
        print('No user found. Please register first.')