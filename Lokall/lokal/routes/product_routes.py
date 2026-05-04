from datetime import datetime, timezone
from flask import render_template, redirect, url_for, flash, request, abort, Blueprint
from flask_login import login_required, current_user
from lokal.models import db, Product
from lokal.forms import ProductForm
from lokal.utils import generate_whatsapp_link

product_bp = Blueprint('product', __name__)

@product_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new_product():
    form = ProductForm()
    if form.validate_on_submit():
        image_url = None
        if form.image_url_main.data:
            image_url = form.image_url_main.data
        # If you added file upload, handle it here
        product = Product(
            title=form.title.data,
            description=form.description.data,
            category=form.category.data,
            price_usd=form.price_usd.data,
            price_zig=form.price_zig.data,
            condition=form.condition.data,
            image_url_main=image_url,
            seller_id=current_user.id,
            status='Available'
        )
        # Set expiry date 30 days from now (if column exists)
        if hasattr(Product, 'expires_at'):
            product.expires_at = datetime.now(timezone.utc).replace(tzinfo=timezone.utc) + timedelta(days=30)
        db.session.add(product)
        db.session.commit()
        flash('Your listing has been posted!', 'success')
        return redirect(url_for('product.product_detail', product_id=product.id))
    return render_template('post_listing.html', form=form)

@product_bp.route('/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    seller = product.seller
    whatsapp_link = None
    if seller.whatsapp_linked and product.price_usd:
        whatsapp_link = generate_whatsapp_link(seller.phone_number, product.title, product.price_usd)
    now = datetime.now(timezone.utc)
    return render_template('product_detail.html', product=product, seller=seller, whatsapp_link=whatsapp_link, now=now)

@product_bp.route('/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_product(product_id):
    product = Product.query.get_or_404(product_id)
    if product.seller_id != current_user.id:
        abort(403)
    form = ProductForm(obj=product)
    if form.validate_on_submit():
        product.title = form.title.data
        product.description = form.description.data
        product.category = form.category.data
        product.price_usd = form.price_usd.data
        product.price_zig = form.price_zig.data
        product.condition = form.condition.data
        if form.image_url_main.data:
            product.image_url_main = form.image_url_main.data
        db.session.commit()
        flash('Listing updated!', 'success')
        return redirect(url_for('product.product_detail', product_id=product.id))
    return render_template('edit_listing.html', form=form, product=product)

@product_bp.route('/<int:product_id>/delete', methods=['POST'])
@login_required
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    if product.seller_id != current_user.id:
        abort(403)
    db.session.delete(product)
    db.session.commit()
    flash('Listing deleted.', 'success')
    return redirect(url_for('main.index'))

@product_bp.route('/<int:product_id>/toggle-status')
@login_required
def toggle_status(product_id):
    product = Product.query.get_or_404(product_id)
    if product.seller_id != current_user.id:
        abort(403)
    if product.status == 'Available':
        product.status = 'Reserved'
        flash('Listing marked as Reserved.', 'info')
    elif product.status == 'Reserved':
        product.status = 'Available'
        flash('Listing marked as Available.', 'info')
    else:
        flash('Sold items cannot be changed.', 'warning')
    db.session.commit()
    return redirect(url_for('product.product_detail', product_id=product.id))

@product_bp.route('/<int:product_id>/relist')
@login_required
def relist(product_id):
    product = Product.query.get_or_404(product_id)
    if product.seller_id != current_user.id:
        abort(403)
    if hasattr(Product, 'expires_at'):
        product.expires_at = datetime.now(timezone.utc) + timedelta(days=30)
    product.status = 'Available'
    db.session.commit()
    flash('Listing renewed for 30 days!', 'success')
    return redirect(url_for('product.product_detail', product_id=product.id))