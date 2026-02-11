from flask import render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from app import db
from app.reports import bp
from app.models import Expense, Sale, Farm
from sqlalchemy import func
from datetime import datetime, timedelta

@bp.route('/')
@login_required
def index():
    if current_user.role not in ['admin', 'manager']:
        flash('Lama ogola. Warbixinada waxaa geli kara oo keliya maamulka.', 'warning')
        return redirect(url_for('dashboard.index'))
    # Filters
    farm_id = request.args.get('farm_id', type=int)
    from_date = request.args.get('from_date')
    to_date = request.args.get('to_date')
    
    if not from_date:
        from_date = (datetime.utcnow() - timedelta(days=30)).strftime('%Y-%m-%d')
    if not to_date:
        to_date = datetime.utcnow().strftime('%Y-%m-%d')
        
    # Query building
    expense_query = Expense.query.filter(Expense.date.between(from_date, to_date))
    sale_query = Sale.query.filter(Sale.date.between(from_date, to_date))
    
    if farm_id:
        expense_query = expense_query.filter_by(farm_id=farm_id)
        sale_query = sale_query.filter_by(farm_id=farm_id)
        
    expenses = expense_query.order_by(Expense.date.desc()).all()
    sales = sale_query.order_by(Sale.date.desc()).all()
    
    # Summaries
    total_expenses = sum(e.total_cost for e in expenses)
    total_sales = sum(s.total_price for s in sales)
    net_profit = total_sales - total_expenses
    
    farms = Farm.query.all()
    
    return render_template('reports/index.html', title='Warbixinada',
                           expenses=expenses, sales=sales,
                           total_expenses=total_expenses, total_sales=total_sales, net_profit=net_profit,
                           farms=farms, farm_id=farm_id, from_date=from_date, to_date=to_date)
