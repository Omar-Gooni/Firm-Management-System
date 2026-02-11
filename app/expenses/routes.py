from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.expenses import bp
from app.models import Expense, Farm, Field
from app.expenses.forms import ExpenseForm

@bp.route('/')
@login_required
def index():
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola. Shaqaaluhu ma geli karaan xogta maaliyadda.', 'warning')
        return redirect(url_for('dashboard.index'))
    expenses = Expense.query.order_by(Expense.date.desc()).all()
    return render_template('expenses/index.html', title='Kharashka', expenses=expenses)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('dashboard.index'))
    form = ExpenseForm()
    # Populate choices
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    form.field_id.choices = [(0, 'None')] + [(f.id, f"{f.farm.name} - {f.name}") for f in Field.query.all()]
    
    if form.validate_on_submit():
        total_cost = form.quantity.data * form.unit_cost.data
        expense = Expense(
            farm_id=form.farm_id.data,
            field_id=form.field_id.data if form.field_id.data != 0 else None,
            date=form.date.data,
            category=form.category.data,
            item=form.item.data,
            quantity=form.quantity.data,
            unit=form.unit.data,
            unit_cost=form.unit_cost.data,
            total_cost=total_cost,
            vendor=form.vendor.data,
            payment_method=form.payment_method.data,
            reference_no=form.reference_no.data,
            notes=form.notes.data,
            created_by=current_user.id
        )
        db.session.add(expense)
        db.session.commit()
        flash('Kharashka waa la diwaangeliyay si guul ah!', 'success')
        return redirect(url_for('expenses.index'))
    return render_template('expenses/form.html', title='Ku dar Kharash', form=form)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    expense = Expense.query.get_or_404(id)
    if current_user.role not in ['admin', 'manager'] and expense.created_by != current_user.id:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('expenses.index'))
    
    form = ExpenseForm(obj=expense)
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    form.field_id.choices = [(0, 'None')] + [(f.id, f"{f.farm.name} - {f.name}") for f in Field.query.all()]
    
    if form.validate_on_submit():
        expense.farm_id = form.farm_id.data
        expense.field_id = form.field_id.data if form.field_id.data != 0 else None
        expense.date = form.date.data
        expense.category = form.category.data
        expense.item = form.item.data
        expense.quantity = form.quantity.data
        expense.unit = form.unit.data
        expense.unit_cost = form.unit_cost.data
        expense.total_cost = form.quantity.data * form.unit_cost.data
        expense.vendor = form.vendor.data
        expense.payment_method = form.payment_method.data
        expense.reference_no = form.reference_no.data
        expense.notes = form.notes.data
        
        db.session.commit()
        flash('Kharashka waa la cusbooneysiiyay si guul ah!', 'success')
        return redirect(url_for('expenses.index'))
    
    # Pre-select field_id if it exists
    if not form.is_submitted():
        form.field_id.data = expense.field_id if expense.field_id else 0
        
    return render_template('expenses/form.html', title='Wax ka bixi Kharashka', form=form)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    expense = Expense.query.get_or_404(id)
    if current_user.role not in ['admin', 'manager'] and expense.created_by != current_user.id:
        flash('Permission denied.', 'danger')
        return redirect(url_for('expenses.index'))
    
    db.session.delete(expense)
    db.session.commit()
    flash('Kharashka waa la tirtiray.', 'success')
    return redirect(url_for('expenses.index'))
