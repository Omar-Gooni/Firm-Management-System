from flask_wtf import FlaskForm
from wtforms import StringField, DateField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired
from datetime import datetime

class TaskPlanForm(FlaskForm):
    farm_id = SelectField('Beerta', coerce=int, validators=[DataRequired()])
    field_id = SelectField('Goobta', coerce=int)
    title = StringField('Cinwaanka', validators=[DataRequired()])
    task_type = SelectField('Nooca Hawsha', choices=[
        ('plowing', 'Falid'),
        ('planting', 'Beerid'),
        ('irrigation', 'Waraabin'),
        ('spraying', 'Buufin'),
        ('weeding', 'Ka bixinta dooga'),
        ('harvesting', 'Goosasho'),
        ('maintenance', 'Dayactir'),
        ('scouting', 'Kormeer'),
        ('other', 'Kale')
    ])
    planned_date = DateField('Taariikhda Qorshaysan', default=datetime.utcnow, validators=[DataRequired()])
    priority = SelectField('Mudnaanta Hawsha', choices=[
        ('low', 'Hoose'),
        ('medium', 'Dhexe'),
        ('high', 'Sare')
    ], default='medium')
    assigned_to = SelectField('Loo igmaday', coerce=int)
    notes = TextAreaField('Faallooyin')
    submit = SubmitField('Keydi Qorshaha')
