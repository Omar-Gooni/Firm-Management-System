from app import create_app, db
from app.models import User, Farm, Field, Crop, Activity, Expense, Sale, TaskPlan, InventoryItem, ActivityWorker
from datetime import datetime, timedelta

app = create_app()

def seed():
    with app.app_context():
        # Drop and create tables
        db.drop_all()
        db.create_all()

        print("Seeding database...")

        # Users
        admin = User(username='admin', email='admin@example.com', full_name='Omar Gooni', phone='0615123456', role='admin')
        admin.set_password('admin123')
        
        manager = User(username='manager', email='manager@example.com', full_name='Ahmed Ali', phone='0615999999', role='manager')
        manager.set_password('manager123')
        
        worker1 = User(username='worker1', email='worker1@example.com', full_name='Hassan Mohamed', phone='0615000001', role='worker')
        worker1.set_password('worker123')
        
        worker2 = User(username='worker2', email='worker2@example.com', full_name='Fartun Abdi', phone='0615000002', role='worker')
        worker2.set_password('worker123')
        
        db.session.add_all([admin, manager, worker1, worker2])
        db.session.flush()

        # Farms
        farm1 = Farm(name='Daru-al-falaax A', location='Afgooye', owner_name='Omar Gooni', notes='Primary vegetable farm')
        farm2 = Farm(name='Daru-al-falaax B', location='Jowhar', owner_name='Omar Gooni', notes='Fruit and livestock')
        db.session.add_all([farm1, farm2])
        db.session.flush()

        # Fields
        f1 = Field(farm_id=farm1.id, name='North Sector', size=2.5, unit='ha', soil_type='Clay-Loam')
        f2 = Field(farm_id=farm1.id, name='East Garden', size=1.2, unit='ha', soil_type='Sandy')
        f3 = Field(farm_id=farm2.id, name='River Side', size=5.0, unit='ha', soil_type='Silt')
        db.session.add_all([f1, f2, f3])
        db.session.flush()

        # Crops
        c1 = Crop(name='Maize / Galay', variety='Pioneer 30G19', season='Gu')
        c2 = Crop(name='Tomatoes / Yaanyo', variety='Roma VF', season='Gu')
        c3 = Crop(name='Onions / Basal', variety='Red Creole', season='Deyr')
        db.session.add_all([c1, c2, c3])
        db.session.flush()

        # Inventory
        inv1 = InventoryItem(farm_id=farm1.id, name='DAP Fertilizer', category='fertilizer', unit='bag', qty_on_hand=50, reorder_level=10)
        inv2 = InventoryItem(farm_id=farm1.id, name='Maize Seeds', category='seeds', unit='kg', qty_on_hand=100, reorder_level=20)
        db.session.add_all([inv1, inv2])

        # Activities
        act1 = Activity(farm_id=farm1.id, field_id=f1.id, date=datetime.utcnow().date(), 
                        activity_type='planting', description='Planting maize seeds in north sector', 
                        status='done', created_by=admin.id)
        db.session.add(act1)
        db.session.flush()
        
        # Activity Workers
        aw1 = ActivityWorker(activity_id=act1.id, user_id=worker1.id, wage_type='daily', wage_amount=15.0)
        aw2 = ActivityWorker(activity_id=act1.id, user_id=worker2.id, wage_type='daily', wage_amount=15.0)
        db.session.add_all([aw1, aw2])

        # Expenses
        e1 = Expense(farm_id=farm1.id, date=datetime.utcnow().date()-timedelta(days=2), category='seeds', 
                     item='Maize Seeds Purchase', quantity=20, unit='kg', unit_cost=3.5, total_cost=70.0, created_by=admin.id)
        e2 = Expense(farm_id=farm1.id, date=datetime.utcnow().date(), category='labor', 
                     item='Planting labor payment', quantity=2, unit='person', unit_cost=15.0, total_cost=30.0, created_by=admin.id)
        db.session.add_all([e1, e2])

        # Sales
        s1 = Sale(farm_id=farm2.id, date=datetime.utcnow().date()-timedelta(days=1), product_name='Mangoes', 
                  quantity=500, unit='kg', unit_price=0.8, total_price=400.0, customer_name='Mogadishu Market', created_by=admin.id)
        db.session.add(s1)

        # Plans
        p1 = TaskPlan(farm_id=farm1.id, title='Irrigation', task_type='irrigation', 
                      planned_date=datetime.utcnow().date()+timedelta(days=1), priority='high', status='todo')
        p2 = TaskPlan(farm_id=farm1.id, title='Weeding Onions', task_type='weeding', 
                      planned_date=datetime.utcnow().date()+timedelta(days=5), priority='medium', status='todo')
        db.session.add_all([p1, p2])

        db.session.commit()
        print("Database seeded successfully!")
        print("Admin user: admin / admin123")

if __name__ == '__main__':
    seed()
