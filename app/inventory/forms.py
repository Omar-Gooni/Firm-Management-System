from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired

class InventoryItemForm(FlaskForm):
    farm_id = SelectField('Beerta', coerce=int, validators=[DataRequired()])
    name = StringField('Magaca Shayga', validators=[DataRequired()])
    category = SelectField('Qaybta', choices=[
        ('seeds', 'Abuur'),
        ('fertilizer', 'Digada'),
        ('pesticide', 'Buufin'),
        ('tools', 'Qalabka'),
        ('fuel', 'Shidaal'),
        ('other', 'Kale')
    ], validators=[DataRequired()])
    unit = StringField('Halbeegga', validators=[DataRequired()])
    qty_on_hand = FloatField('Cadadka markaas jira', default=0)
    reorder_level = FloatField('Heerka digniinta', default=0)
    submit = SubmitField('Keydi Shayga')

class InventoryTxnForm(FlaskForm):
    txn_type = SelectField('Nooca Dhaqdhaqaaqa', choices=[
        ('in', 'Soo galay'),
        ('out', 'Baxay'),
        ('adjust', 'Saxid')
    ], validators=[DataRequired()])
    quantity = FloatField('Cadadka', validators=[DataRequired()])
    unit_cost = FloatField('Qiimaha halkii xabo ($)', default=0)
    reference = StringField('Tixraac (tusaale. Rasiidh #)')
    notes = TextAreaField('Faallooyin')
    submit = SubmitField('Keydi Dhaqdhaqaaqa')
