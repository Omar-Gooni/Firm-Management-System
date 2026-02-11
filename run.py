from app import create_app, db
from app.models import User, Farm, Field, Crop, FieldCrop, Activity, Expense, Sale, InventoryItem, InventoryTxn, TaskPlan

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'User': User,
        'Farm': Farm,
        'Field': Field,
        'Crop': Crop,
        'Activity': Activity,
        'Expense': Expense,
        'Sale': Sale,
        'InventoryItem': InventoryItem,
        'TaskPlan': TaskPlan
    }

if __name__ == '__main__':
    app.run(debug=True)
