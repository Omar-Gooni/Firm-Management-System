from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired

class CropForm(FlaskForm):
    name = StringField('Magaca Dalagga', validators=[DataRequired()])
    variety = StringField('Nooca/Jaadka')
    season = StringField('Xilliga')
    notes = TextAreaField('Faallooyin')
    submit = SubmitField('Keydi')
