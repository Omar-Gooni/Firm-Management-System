from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError
from app.models import User

class LoginForm(FlaskForm):
    username = StringField('Magaca', validators=[DataRequired()])
    password = PasswordField('Furaha', validators=[DataRequired()])
    remember_me = BooleanField('Isii xasuuso')
    submit = SubmitField('Soo gal')

class RegistrationForm(FlaskForm):
    username = StringField('Magaca', validators=[DataRequired()])
    email = StringField('Email-ka', validators=[DataRequired(), Email()])
    full_name = StringField('Magaca oo Buuxa', validators=[DataRequired()])
    phone = StringField('Taleefanka', validators=[DataRequired()])
    role = SelectField('Kaalinta', choices=[
        ('admin', 'Maamule'),
        ('manager', 'Kormeeraya'),
        ('worker', 'Shaqaale')
    ], validators=[DataRequired()])
    password = PasswordField('Furaha', validators=[DataRequired()])
    password2 = PasswordField('Ku celi Furaha', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Diiwaangeli')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Fadlan isticmaal magac kale.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Fadlan isticmaal email kale.')
