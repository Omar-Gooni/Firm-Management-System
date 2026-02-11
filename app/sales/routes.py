from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.sales import bp
from app.models import Sale, Farm, Crop
from app.sales.forms import SaleForm

@bp.route('/')
@login_required
def index():
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola. Shaqaaluhu ma geli karaan xogta iibka.', 'warning')
        return redirect(url_for('dashboard.index'))
    sales = Sale.query.order_by(Sale.date.desc()).all()
    return render_template('sales/index.html', title='Iibka', sales=sales)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('dashboard.index'))
    form = SaleForm()
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    form.crop_id.choices = [(0, 'None')] + [(c.id, c.name) for c in Crop.query.all()]
    
    if form.validate_on_submit():
        total_price = form.quantity.data * form.unit_price.data
        sale = Sale(
            farm_id=form.farm_id.data,
            crop_id=form.crop_id.data if form.crop_id.data != 0 else None,
            date=form.date.data,
            product_name=form.product_name.data,
            quantity=form.quantity.data,
            unit=form.unit.data,
            unit_price=form.unit_price.data,
            total_price=total_price,
            customer_name=form.customer_name.data,
            customer_phone=form.customer_phone.data,
            payment_method=form.payment_method.data,
            invoice_no=form.invoice_no.data,
            notes=form.notes.data,
            created_by=current_user.id
        )
        db.session.add(sale)
        db.session.commit()
        flash('Iibka waa la diwaangeliyay si guul ah!', 'success')
        return redirect(url_for('sales.index'))
    return render_template('sales/form.html', title='Diiwaangeli Iib', form=form)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    sale = Sale.query.get_or_404(id)
    if current_user.role not in ['admin', 'manager'] and sale.created_by != current_user.id:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('sales.index'))
    
    form = SaleForm(obj=sale)
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    form.crop_id.choices = [(0, 'None')] + [(c.id, c.name) for c in Crop.query.all()]
    
    if form.validate_on_submit():
        sale.farm_id = form.farm_id.data
        sale.crop_id = form.crop_id.data if form.crop_id.data != 0 else None
        sale.date = form.date.data
        sale.product_name = form.product_name.data
        sale.quantity = form.quantity.data
        sale.unit = form.unit.data
        sale.unit_price = form.unit_price.data
        sale.total_price = form.quantity.data * form.unit_price.data
        sale.customer_name = form.customer_name.data
        sale.customer_phone = form.customer_phone.data
        sale.payment_method = form.payment_method.data
        sale.invoice_no = form.invoice_no.data
        sale.notes = form.notes.data
        
        db.session.commit()
        flash('Iibka waa la cusbooneysiiyay si guul ah!', 'success')
        return redirect(url_for('sales.index'))
    
    if not form.is_submitted():
        form.crop_id.data = sale.crop_id if sale.crop_id else 0
        
    return render_template('sales/form.html', title='Wax ka bixi Iibka', form=form)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    sale = Sale.query.get_or_404(id)
    if current_user.role not in ['admin', 'manager'] and sale.created_by != current_user.id:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('sales.index'))
    
    db.session.delete(sale)
    db.session.commit()
    flash('Iibka waa la tirtiray.', 'success')
    return redirect(url_for('sales.index'))
