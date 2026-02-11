from datetime import datetime
from app import db, login
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True, nullable=False)
    email = db.Column(db.String(120), index=True, unique=True, nullable=False)
    full_name = db.Column(db.String(128))
    phone = db.Column(db.String(20))
    role = db.Column(db.String(20), default='worker') # admin, manager, worker
    password_hash = db.Column(db.String(128))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

@login.user_loader
def load_user(id):
    return User.query.get(int(id))

class Farm(db.Model):
    __tablename__ = 'farms'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    location = db.Column(db.String(256))
    owner_name = db.Column(db.String(128))
    notes = db.Column(db.Text)
    fields = db.relationship('Field', backref='farm', lazy='dynamic')
    activities = db.relationship('Activity', backref='farm', lazy='dynamic')
    expenses = db.relationship('Expense', backref='farm', lazy='dynamic')
    sales = db.relationship('Sale', backref='farm', lazy='dynamic')
    task_plans = db.relationship('TaskPlan', backref='farm', lazy='dynamic')

    def __repr__(self):
        return f'<Farm {self.name}>'

class Field(db.Model):
    __tablename__ = 'fields'
    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, db.ForeignKey('farms.id'), nullable=False)
    name = db.Column(db.String(128), nullable=False)
    size = db.Column(db.Float)
    unit = db.Column(db.String(20)) # ha, acre
    soil_type = db.Column(db.String(64))
    notes = db.Column(db.Text)
    field_crops = db.relationship('FieldCrop', backref='field', lazy='dynamic')
    task_plans = db.relationship('TaskPlan', backref='field', lazy='dynamic')

class Crop(db.Model):
    __tablename__ = 'crops'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    variety = db.Column(db.String(128))
    season = db.Column(db.String(64))
    notes = db.Column(db.Text)
    field_crops = db.relationship('FieldCrop', backref='crop', lazy='dynamic')

class FieldCrop(db.Model):
    __tablename__ = 'field_crops'
    id = db.Column(db.Integer, primary_key=True)
    field_id = db.Column(db.Integer, db.ForeignKey('fields.id'), nullable=False)
    crop_id = db.Column(db.Integer, db.ForeignKey('crops.id'), nullable=False)
    start_date = db.Column(db.Date, default=datetime.utcnow().date)
    expected_harvest_date = db.Column(db.Date)
    status = db.Column(db.String(20), default='active') # active, harvested, failed

class Activity(db.Model):
    __tablename__ = 'activities'
    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, db.ForeignKey('farms.id'), nullable=False)
    field_id = db.Column(db.Integer, db.ForeignKey('fields.id'))
    date = db.Column(db.Date, default=datetime.utcnow().date)
    activity_type = db.Column(db.String(64)) # plowing, planting, irrigation, etc.
    description = db.Column(db.Text)
    start_time = db.Column(db.Time)
    end_time = db.Column(db.Time)
    status = db.Column(db.String(20), default='pending') # pending, in_progress, done
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    creator = db.relationship('User', foreign_keys=[created_by])
    workers = db.relationship('ActivityWorker', backref='activity', cascade='all, delete-orphan')

class ActivityWorker(db.Model):
    __tablename__ = 'activity_workers'
    id = db.Column(db.Integer, primary_key=True)
    activity_id = db.Column(db.Integer, db.ForeignKey('activities.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    wage_type = db.Column(db.String(20)) # daily, hourly
    wage_amount = db.Column(db.Float)
    hours_worked = db.Column(db.Float)
    notes = db.Column(db.Text)
    user = db.relationship('User')

class Expense(db.Model):
    __tablename__ = 'expenses'
    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, db.ForeignKey('farms.id'), nullable=False)
    field_id = db.Column(db.Integer, db.ForeignKey('fields.id'))
    date = db.Column(db.Date, default=datetime.utcnow().date)
    category = db.Column(db.String(64)) # seeds, fertilizer, etc.
    item = db.Column(db.String(128))
    quantity = db.Column(db.Float)
    unit = db.Column(db.String(20))
    unit_cost = db.Column(db.Float)
    total_cost = db.Column(db.Float)
    vendor = db.Column(db.String(128))
    payment_method = db.Column(db.String(64))
    reference_no = db.Column(db.String(64))
    notes = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    creator = db.relationship('User', foreign_keys=[created_by])

class Sale(db.Model):
    __tablename__ = 'sales'
    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, db.ForeignKey('farms.id'), nullable=False)
    field_id = db.Column(db.Integer, db.ForeignKey('fields.id'))
    crop_id = db.Column(db.Integer, db.ForeignKey('crops.id'))
    date = db.Column(db.Date, default=datetime.utcnow().date)
    product_name = db.Column(db.String(128))
    quantity = db.Column(db.Float)
    unit = db.Column(db.String(20))
    unit_price = db.Column(db.Float)
    total_price = db.Column(db.Float)
    customer_name = db.Column(db.String(128))
    customer_phone = db.Column(db.String(20))
    payment_method = db.Column(db.String(64))
    invoice_no = db.Column(db.String(64))
    notes = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    creator = db.relationship('User', foreign_keys=[created_by])

class InventoryItem(db.Model):
    __tablename__ = 'inventory_items'
    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, db.ForeignKey('farms.id'), nullable=False)
    name = db.Column(db.String(128), nullable=False)
    category = db.Column(db.String(64))
    unit = db.Column(db.String(20))
    qty_on_hand = db.Column(db.Float, default=0)
    reorder_level = db.Column(db.Float, default=0)
    transactions = db.relationship('InventoryTxn', backref='item', lazy='dynamic')

class InventoryTxn(db.Model):
    __tablename__ = 'inventory_transactions'
    id = db.Column(db.Integer, primary_key=True)
    item_id = db.Column(db.Integer, db.ForeignKey('inventory_items.id'), nullable=False)
    date = db.Column(db.Date, default=datetime.utcnow().date)
    txn_type = db.Column(db.String(20)) # in, out, adjust
    quantity = db.Column(db.Float)
    unit_cost = db.Column(db.Float)
    reference = db.Column(db.String(128))
    notes = db.Column(db.Text)

class TaskPlan(db.Model):
    __tablename__ = 'task_plans'
    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, db.ForeignKey('farms.id'), nullable=False)
    field_id = db.Column(db.Integer, db.ForeignKey('fields.id'))
    title = db.Column(db.String(128), nullable=False)
    task_type = db.Column(db.String(64))
    planned_date = db.Column(db.Date)
    priority = db.Column(db.String(20)) # low, medium, high
    assigned_to = db.Column(db.Integer, db.ForeignKey('users.id'))
    status = db.Column(db.String(20), default='todo') # todo, in_progress, done
    notes = db.Column(db.Text)
    
    assignee = db.relationship('User', foreign_keys=[assigned_to], backref='assigned_tasks')
