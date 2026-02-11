from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.planning import bp
from app.models import TaskPlan, Farm, Field, User
from app.planning.forms import TaskPlanForm

@bp.route('/')
@login_required
def index():
    if current_user.role in ['admin', 'manager']:
        tasks = TaskPlan.query.order_by(TaskPlan.planned_date.asc()).all()
    else:
        tasks = TaskPlan.query.filter_by(assigned_to=current_user.id).order_by(TaskPlan.planned_date.asc()).all()
    return render_template('planning/index.html', title='Qorshaynta', tasks=tasks)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola. Kaliya maamulayaasha ayaa ku dari kara hawlo.', 'danger')
        return redirect(url_for('planning.index'))
    form = TaskPlanForm()
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    form.field_id.choices = [(0, 'None')] + [(f.id, f"{f.farm.name} - {f.name}") for f in Field.query.all()]
    form.assigned_to.choices = [(0, 'Lama xilsaarin')] + [(u.id, u.full_name) for u in User.query.filter_by(is_active=True).all()]
    
    if form.validate_on_submit():
        task = TaskPlan(
            farm_id=form.farm_id.data,
            field_id=form.field_id.data if form.field_id.data != 0 else None,
            title=form.title.data,
            task_type=form.task_type.data,
            planned_date=form.planned_date.data,
            priority=form.priority.data,
            assigned_to=form.assigned_to.data if form.assigned_to.data != 0 else None,
            notes=form.notes.data
        )
        db.session.add(task)
        db.session.commit()
        flash('Qorshaha hawsha waa lagu daray si guul ah!', 'success')
        return redirect(url_for('planning.index'))
    return render_template('planning/form.html', title='Ku dar Qorshe Hawleed', form=form)

@bp.route('/<int:id>/update_status', methods=['POST'])
@login_required
def update_status(id):
    task = TaskPlan.query.get_or_404(id)
    if current_user.role not in ['admin', 'manager'] and task.assigned_to != current_user.id:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('planning.index'))
        
    new_status = request.form.get('status')
    if new_status in ['todo', 'in_progress', 'done']:
        task.status = new_status
        db.session.commit()
        flash('Xaaladda hawsha waa la cusbooneysiiyay!', 'success')
    return redirect(url_for('planning.index'))

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('planning.index'))
    task = TaskPlan.query.get_or_404(id)
    form = TaskPlanForm(obj=task)
    form.farm_id.choices = [(f.id, f.name) for f in Farm.query.all()]
    form.field_id.choices = [(0, 'None')] + [(f.id, f"{f.farm.name} - {f.name}") for f in Field.query.all()]
    form.assigned_to.choices = [(0, 'Lama xilsaarin')] + [(u.id, u.full_name) for u in User.query.filter_by(is_active=True).all()]
    
    if form.validate_on_submit():
        task.farm_id = form.farm_id.data
        task.field_id = form.field_id.data if form.field_id.data != 0 else None
        task.title = form.title.data
        task.task_type = form.task_type.data
        task.planned_date = form.planned_date.data
        task.priority = form.priority.data
        task.assigned_to = form.assigned_to.data if form.assigned_to.data != 0 else None
        task.notes = form.notes.data
        
        db.session.commit()
        flash('Qorshaha hawsha waa la cusbooneysiiyay!', 'success')
        return redirect(url_for('planning.index'))
    
    if not form.is_submitted():
        form.field_id.data = task.field_id if task.field_id else 0
        form.assigned_to.data = task.assigned_to if task.assigned_to else 0
        
    return render_template('planning/form.html', title='Wax ka bixi Qorshaha', form=form)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola.', 'danger')
        return redirect(url_for('planning.index'))
    task = TaskPlan.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    flash('Qorshaha hawsha waa la tirtiray.', 'success')
    return redirect(url_for('planning.index'))
