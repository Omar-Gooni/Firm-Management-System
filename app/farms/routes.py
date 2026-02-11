from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.farms import bp
from app.models import Farm, Field, FieldCrop, Crop, Activity, Expense, Sale
from app.farms.forms import FarmForm, FieldForm
from sqlalchemy import func
from datetime import datetime

@bp.route('/')
@login_required
def index():
    farms = Farm.query.all()
    return render_template('farms/index.html', title='Beeraha', farms=farms)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_farm():
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('farms.index'))
    form = FarmForm()
    if form.validate_on_submit():
        farm = Farm(name=form.name.data, location=form.location.data, 
                    owner_name=form.owner_name.data, notes=form.notes.data)
        db.session.add(farm)
        db.session.commit()
        flash('Beer cusub ayaa lagu daray si guul ah!', 'success')
        return redirect(url_for('farms.index'))
    return render_template('farms/farm_form.html', title='Ku dar Beer', form=form)

@bp.route('/<int:id>')
@login_required
def details(id):
    farm = Farm.query.get_or_404(id)
    # Stats calculations
    start_of_month = datetime.utcnow().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    monthly_expenses = db.session.query(func.sum(Expense.total_cost)).filter(Expense.farm_id == id, Expense.date >= start_of_month).scalar() or 0
    monthly_sales = db.session.query(func.sum(Sale.total_price)).filter(Sale.farm_id == id, Sale.date >= start_of_month).scalar() or 0
    
    return render_template('farms/details.html', title=farm.name, farm=farm, 
                           monthly_expenses=monthly_expenses, monthly_sales=monthly_sales,
                           Activity=Activity, Expense=Expense, Sale=Sale, datetime=datetime, func=func)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_farm(id):
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('farms.index'))
    farm = Farm.query.get_or_404(id)
    form = FarmForm(obj=farm)
    if form.validate_on_submit():
        farm.name = form.name.data
        farm.location = form.location.data
        farm.owner_name = form.owner_name.data
        farm.notes = form.notes.data
        db.session.commit()
        flash('Macluumaadka beerta waa la cusbooneysiiyay!', 'success')
        return redirect(url_for('farms.index'))
    return render_template('farms/farm_form.html', title='Wax ka bixi Beerta', form=form)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_farm(id):
    if current_user.role != 'admin':
        flash('Kaliya maamulayaasha ayaa tirtiri kara beeraha.', 'danger')
        return redirect(url_for('farms.index'))
    farm = Farm.query.get_or_404(id)
    db.session.delete(farm)
    db.session.commit()
    flash('Beerta waa la tirtiray.', 'success')
    return redirect(url_for('farms.index'))

# Fields
@bp.route('/<int:farm_id>/fields/add', methods=['GET', 'POST'])
@login_required
def add_field(farm_id):
    farm = Farm.query.get_or_404(farm_id)
    form = FieldForm()
    if form.validate_on_submit():
        field = Field(farm_id=farm.id, name=form.name.data, size=form.size.data, 
                      unit=form.unit.data, soil_type=form.soil_type.data, notes=form.notes.data)
        db.session.add(field)
        db.session.commit()
        flash('Goob cusub ayaa lagu daray!', 'success')
        return redirect(url_for('farms.details', id=farm.id))
    return render_template('farms/field_form.html', title='Ku dar Goob', form=form, farm=farm)
