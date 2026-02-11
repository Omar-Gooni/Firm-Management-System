from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, DateField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired
from datetime import datetime

class SaleForm(FlaskForm):
    farm_id = SelectField('Beerta', coerce=int, validators=[DataRequired()])
    crop_id = SelectField('Dalagga', coerce=int)
    date = DateField('Taariikhda', default=datetime.utcnow, validators=[DataRequired()])
    product_name = StringField('Shayga Iibka ah', validators=[DataRequired()])
    quantity = FloatField('Cadadka', validators=[DataRequired()])
    unit = StringField('Halbeegga')
    unit_price = FloatField('Qiimaha halkii xabo', validators=[DataRequired()])
    customer_name = StringField('Magaca Macmiilka')
    customer_phone = StringField('Taleefanka Macmiilka')
    payment_method = SelectField('Habka lacag bixinta', choices=[
        ('cash', 'Kaash'),
        ('evc', 'EVC Plus / Zaad / Sahal'),
        ('bank', 'Xawaalad Bangi'),
        ('credit', 'Amaah')
    ])
    invoice_no = StringField('Lambarka Biilka')
    notes = TextAreaField('Faallooyin')
    submit = SubmitField('Keydi Iibka')
