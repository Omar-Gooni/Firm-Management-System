from flask import render_template
from flask_login import login_required, current_user
from app import db
from app.dashboard import bp
from app.models import Farm, Activity, Expense, Sale, TaskPlan
from sqlalchemy import func
from datetime import datetime, timedelta

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    today = datetime.utcnow().date()
    start_of_month = today.replace(day=1)
    
    if current_user.role in ['admin', 'manager']:
        # KPIs
        total_expenses = db.session.query(func.sum(Expense.total_cost)).filter(Expense.date >= start_of_month).scalar() or 0
        total_income = db.session.query(func.sum(Sale.total_price)).filter(Sale.date >= start_of_month).scalar() or 0
        profit = total_income - total_expenses
        
        activities_today = Activity.query.filter_by(date=today).count()
        pending_tasks = TaskPlan.query.filter(TaskPlan.status != 'done').count()
        
        # Lists
        recent_activities = Activity.query.order_by(Activity.date.desc()).limit(5).all()
        upcoming_tasks = TaskPlan.query.filter(TaskPlan.status != 'done').order_by(TaskPlan.planned_date.asc()).limit(5).all()
        
        return render_template('dashboard/index.html', title='Bogga Hore',
                               total_expenses=total_expenses, total_income=total_income,
                               profit=profit, activities_today=activities_today,
                               pending_tasks=pending_tasks, recent_activities=recent_activities,
                               upcoming_tasks=upcoming_tasks)
    else:
        # Worker Specific Dashboard
        my_tasks_count = TaskPlan.query.filter_by(assigned_to=current_user.id).filter(TaskPlan.status != 'done').count()
        completed_tasks_count = TaskPlan.query.filter_by(assigned_to=current_user.id).filter_by(status='done').count()
        
        from app.models import ActivityWorker
        my_activities_count = ActivityWorker.query.filter_by(user_id=current_user.id).count()
        
        # Lists
        my_upcoming_tasks = TaskPlan.query.filter_by(assigned_to=current_user.id).filter(TaskPlan.status != 'done').order_by(TaskPlan.planned_date.asc()).limit(5).all()
        
        # Get actual activity objects for the worker
        my_recent_activities = Activity.query.join(ActivityWorker).filter(ActivityWorker.user_id == current_user.id).order_by(Activity.date.desc()).limit(5).all()
        
        return render_template('dashboard/index.html', title='Shaqadayda',
                               my_tasks_count=my_tasks_count,
                               completed_tasks_count=completed_tasks_count,
                               my_activities_count=my_activities_count,
                               upcoming_tasks=my_upcoming_tasks,
                               recent_activities=my_recent_activities)


