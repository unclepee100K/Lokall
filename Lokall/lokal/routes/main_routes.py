from flask import render_template, request, redirect, url_for, session, flash, Blueprint
from lokal.models import Product, db
from sqlalchemy import or_
from datetime import datetime, timezone

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    search_query = request.args.get('q', '')
    category_filter = request.args.get('category', '')
    page = request.args.get('page', 1, type=int)
    per_page = 12

    query = Product.query.filter_by(status='Available')
    # Filter out expired products if expires_at column exists
    if hasattr(Product, 'expires_at'):
        query = query.filter(Product.expires_at > datetime.now(timezone.utc))

    if search_query:
        query = query.filter(
            or_(
                Product.title.ilike(f'%{search_query}%'),
                Product.description.ilike(f'%{search_query}%')
            )
        )
    if category_filter:
        query = query.filter_by(category=category_filter)

    products = query.order_by(Product.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)

    categories = db.session.query(Product.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]

    return render_template('index.html',
                         products=products,
                         search_query=search_query,
                         category_filter=category_filter,
                         categories=categories)

@main_bp.route('/privacy-policy')
def privacy_policy():
    return render_template('privacy_policy.html')

@main_bp.route('/set-currency/<currency>')
def set_currency(currency):
    if currency in ['USD', 'ZiG']:
        session['currency'] = currency
        flash(f'Currency switched to {currency}', 'success')
    else:
        flash('Invalid currency', 'danger')
    return redirect(request.referrer or url_for('main.index'))