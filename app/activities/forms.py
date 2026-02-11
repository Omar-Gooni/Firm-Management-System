from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, DateField, TimeField, SubmitField
from wtforms.validators import DataRequired
from datetime import datetime

class ActivityForm(FlaskForm):
    farm_id = SelectField('Beerta', coerce=int, validators=[DataRequired()])
    field_id = SelectField('Goobta', coerce=int)
    date = DateField('Taariikhda', default=datetime.utcnow, validators=[DataRequired()])
    activity_type = SelectField('Nooca Hawsha', choices=[
        ('plowing', 'Falid'),
        ('planting', 'Beerid'),
        ('irrigation', 'Waraabin'),
        ('spraying', 'Buufin'),
        ('weeding', 'Ka bixinta dooga'),
        ('harvesting', 'Goosasho'),
        ('maintenance', 'Dayactir'),
        ('transport', 'Gaadiid'),
        ('other', 'Kale')
    ], validators=[DataRequired()])
    description = TextAreaField('Faahfaahin')
    start_time = TimeField('Waqtiga Bilowga')
    end_time = TimeField('Waqtiga Dhamaadka')
    status = SelectField('Xaaladda', choices=[
        ('pending', 'Waa dhiman yahay'),
        ('in_progress', 'Gacanta ayaa lagu hayaa'),
        ('done', 'Way dhammaatay')
    ], default='pending')
    submit = SubmitField('Keydi Hawsha')
