from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, DateField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired
from datetime import datetime

class ExpenseForm(FlaskForm):
    farm_id = SelectField('Beerta', coerce=int, validators=[DataRequired()])
    field_id = SelectField('Goobta', coerce=int)
    date = DateField('Taariikhda', default=datetime.utcnow, validators=[DataRequired()])
    category = SelectField('Qaybta', choices=[
        ('seeds', 'Abuur'),
        ('fertilizer', 'Digada'),
        ('pesticide', 'Buufin'),
        ('labor', 'Shaqaale'),
        ('fuel', 'Shidaal'),
        ('equipment', 'Qalab'),
        ('water', 'Waraab'),
        ('transport', 'Gaadiid'),
        ('maintenance', 'Dayactir'),
        ('other', 'Kale')
    ], validators=[DataRequired()])
    item = StringField('Shayga', validators=[DataRequired()])
    quantity = FloatField('Cadadka', default=1, validators=[DataRequired()])
    unit = StringField('Halbeegga')
    unit_cost = FloatField('Qiimaha halkii xabo', validators=[DataRequired()])
    vendor = StringField('Ganacsadaha')
    payment_method = SelectField('Habka lacag bixinta', choices=[
        ('cash', 'Kaash'),
        ('evc', 'EVC Plus / Zaad / Sahal'),
        ('bank', 'Xawaalad Bangi'),
        ('credit', 'Amaah')
    ])
    reference_no = StringField('Lambarka Tixraaca')
    notes = TextAreaField('Faallooyin')
    submit = SubmitField('Keydi Kharashka')
