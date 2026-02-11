from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db

from app import db
from app.activities import bp
from app.models import Activity, Farm, Field, User, ActivityWorker
from app.activities.forms import ActivityForm

@bp.route('/')
@login_required
def index():
    activities = Activity.query.order_by(Activity.date.desc()).all()
    return render_template('activities/index.html', title='Hawlaha', activities=activities)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    form = ActivityForm()
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    form.field_id.choices = [(0, 'None')] + [(f.id, f"{f.farm.name} - {f.name}") for f in Field.query.all()]
    
    if form.validate_on_submit():
        activity = Activity(
            farm_id=form.farm_id.data,
            field_id=form.field_id.data if form.field_id.data != 0 else None,
            date=form.date.data,
            activity_type=form.activity_type.data,
            description=form.description.data,
            start_time=form.start_time.data,
            end_time=form.end_time.data,
            status=form.status.data,
            created_by=current_user.id
        )
        db.session.add(activity)
        db.session.commit()
        flash('Hawshan waa la sameeyay si guul ah!', 'success')
        return redirect(url_for('activities.details', id=activity.id))
    return render_template('activities/form.html', title='Ku dar Hawl', form=form)

@bp.route('/<int:id>')
@login_required
def details(id):
    activity = Activity.query.get_or_404(id)
    workers = ActivityWorker.query.filter_by(activity_id=id).all()
    all_users = User.query.filter_by(is_active=True).all()
    return render_template('activities/details.html', title='Faahfaahinta Hawsha', 
                           activity=activity, workers=workers, all_users=all_users)

@bp.route('/<int:id>/assign_worker', methods=['POST'])
@login_required
def assign_worker(id):
    user_id = request.form.get('user_id', type=int)
    wage_type = request.form.get('wage_type')
    wage_amount = request.form.get('wage_amount', type=float)
    
    if not user_id:
        flash('Fadlan dooro shaqaalaha.', 'danger')
        return redirect(url_for('activities.details', id=id))
    
    assignment = ActivityWorker(
        activity_id=id,
        user_id=user_id,
        wage_type=wage_type,
        wage_amount=wage_amount
    )
    db.session.add(assignment)
    db.session.commit()
    flash('Shaqaalaha waa la xilsaaray si guul ah!', 'success')
    return redirect(url_for('activities.details', id=id))

@bp.route('/<int:id>/update_status', methods=['POST'])
@login_required
def update_status(id):
    activity = Activity.query.get_or_404(id)
    new_status = request.form.get('status')
    if new_status in ['pending', 'in_progress', 'done']:
        activity.status = new_status
        db.session.commit()
        flash('Xaaladda waa la cusbooneysiiyay!', 'success')
    return redirect(url_for('activities.details', id=id))

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    activity = Activity.query.get_or_404(id)
    if current_user.role not in ['admin', 'manager'] and activity.created_by != current_user.id:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('activities.index'))
    
    form = ActivityForm(obj=activity)
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    form.field_id.choices = [(0, 'None')] + [(f.id, f"{f.farm.name} - {f.name}") for f in Field.query.all()]
    
    if form.validate_on_submit():
        activity.farm_id = form.farm_id.data
        activity.field_id = form.field_id.data if form.field_id.data != 0 else None
        activity.date = form.date.data
        activity.activity_type = form.activity_type.data
        activity.description = form.description.data
        activity.start_time = form.start_time.data
        activity.end_time = form.end_time.data
        activity.status = form.status.data
        
        db.session.commit()
        flash('Hawshan waa la cusbooneysiiyay si guul ah!', 'success')
        return redirect(url_for('activities.details', id=activity.id))
    
    if not form.is_submitted():
        form.field_id.data = activity.field_id if activity.field_id else 0
        
    return render_template('activities/form.html', title='Wax ka bixi Hawsha', form=form)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    activity = Activity.query.get_or_404(id)
    if current_user.role not in ['admin', 'manager'] and activity.created_by != current_user.id:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('activities.index'))
    
    db.session.delete(activity)
    db.session.commit()
    flash('Hawsha waa la tirtiray.', 'success')
    return redirect(url_for('activities.index'))
