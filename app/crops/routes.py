from flask import render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.crops import bp
from app.models import Crop
from app.crops.forms import CropForm

@bp.route('/')
@login_required
def index():
    crops = Crop.query.all()
    return render_template('crops/index.html', title='Dalagga', crops=crops)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    form = CropForm()
    if form.validate_on_submit():
        crop = Crop(name=form.name.data, variety=form.variety.data, 
                    season=form.season.data, notes=form.notes.data)
        db.session.add(crop)
        db.session.commit()
        flash('Dalag cusub ayaa lagu daray!', 'success')
        return redirect(url_for('crops.index'))
    return render_template('crops/form.html', title='Ku dar Dalag', form=form)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('crops.index'))
    crop = Crop.query.get_or_404(id)
    form = CropForm(obj=crop)
    if form.validate_on_submit():
        crop.name = form.name.data
        crop.variety = form.variety.data
        crop.season = form.season.data
        crop.notes = form.notes.data
        db.session.commit()
        flash('Dalagga waa la cusbooneysiiyay!', 'success')
        return redirect(url_for('crops.index'))
    return render_template('crops/form.html', title='Wax ka bixi Dalagga', form=form)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    if current_user.role != 'admin':
        flash('Kaliya maamulayaasha ayaa tirtiri kara dalagyada.', 'danger')
        return redirect(url_for('crops.index'))
    crop = Crop.query.get_or_404(id)
    db.session.delete(crop)
    db.session.commit()
    flash('Dalagga waa la tirtiray.', 'success')
    return redirect(url_for('crops.index'))
