from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired

class FarmForm(FlaskForm):
    name = StringField('Magaca Beerta', validators=[DataRequired()])
    location = StringField('Goobta')
    owner_name = StringField('Milkiilaha')
    notes = TextAreaField('Faallooyin')
    submit = SubmitField('Keydi')

class FieldForm(FlaskForm):
    name = StringField('Magaca Goobta', validators=[DataRequired()])
    size = FloatField('Baaxadda', validators=[DataRequired()])
    unit = SelectField('Halbeegga', choices=[('ha', 'Hektar'), ('acre', 'Eker')])
    soil_type = StringField('Nooca Ciidda')
    notes = TextAreaField('Faallooyin')
    submit = SubmitField('Keydi')
