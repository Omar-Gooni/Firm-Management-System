from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db

from app import db
from app.inventory import bp
from app.models import InventoryItem, InventoryTxn, Farm
from app.inventory.forms import InventoryItemForm, InventoryTxnForm

@bp.route('/')
@login_required
def index():
    items = InventoryItem.query.all()
    return render_template('inventory/index.html', title='Kaydka', items=items)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    form = InventoryItemForm()
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    if form.validate_on_submit():
        item = InventoryItem(
            farm_id=form.farm_id.data,
            name=form.name.data,
            category=form.category.data,
            unit=form.unit.data,
            qty_on_hand=form.qty_on_hand.data,
            reorder_level=form.reorder_level.data
        )
        db.session.add(item)
        db.session.commit()
        flash('Shayga waa lagu daray kaydka!', 'success')
        return redirect(url_for('inventory.index'))
    return render_template('inventory/form.html', title='Ku dar Shay', form=form)

@bp.route('/<int:id>', methods=['GET', 'POST'])
@login_required
def details(id):
    item = InventoryItem.query.get_or_404(id)
    transactions = InventoryTxn.query.filter_by(item_id=id).order_by(InventoryTxn.date.desc()).all()
    form = InventoryTxnForm()
    
    if form.validate_on_submit():
        txn = InventoryTxn(
            item_id=item.id,
            txn_type=form.txn_type.data,
            quantity=form.quantity.data,
            unit_cost=form.unit_cost.data,
            reference=form.reference.data,
            notes=form.notes.data
        )
        # Update qty on hand
        if form.txn_type.data == 'in':
            item.qty_on_hand += form.quantity.data
        elif form.txn_type.data == 'out':
            item.qty_on_hand -= form.quantity.data
        else: # adjustment
            item.qty_on_hand = form.quantity.data # In adjust, we might want to set absolute value or delta. Let's assume absolute for simple adjust.
            
        db.session.add(txn)
        db.session.commit()
        flash('Dhaqdhaqaaqa waa la diwaangeliyay!', 'success')
        return redirect(url_for('inventory.details', id=item.id))
        
    return render_template('inventory/details.html', title=item.name, item=item, transactions=transactions, form=form)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('inventory.index'))
    item = InventoryItem.query.get_or_404(id)
    form = InventoryItemForm(obj=item)
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    if form.validate_on_submit():
        item.farm_id = form.farm_id.data
        item.name = form.name.data
        item.category = form.category.data
        item.unit = form.unit.data
        item.qty_on_hand = form.qty_on_hand.data
        item.reorder_level = form.reorder_level.data
        db.session.commit()
        flash('Shayga kaydka waa la cusbooneysiiyay!', 'success')
        return redirect(url_for('inventory.index'))
    return render_template('inventory/form.html', title='Wax ka bixi Shayga', form=form)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    if current_user.role != 'admin':
        flash('Kaliya maamulayaasha ayaa tirtiri kara alaabta kaydka.', 'danger')
        return redirect(url_for('inventory.index'))
    item = InventoryItem.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    flash('Shayga waa la tirtiray.', 'success')
    return redirect(url_for('inventory.index'))
