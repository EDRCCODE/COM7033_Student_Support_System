

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length



class RegistrationForm(FlaskForm):
    email = StringField(
        "Email Address",
        validators=[
            DataRequired(),
            Email(),
            Length(max=255)
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=12, max=128)
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match.")
        ]
    )

    submit = SubmitField("Create Account")



class LoginForm(FlaskForm):
    email = StringField(
        "Email Address",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired()
        ]
    )

    submit = SubmitField("Login")



class LogoutForm(FlaskForm):
    submit = SubmitField("Log Out")



class SupportCaseForm(FlaskForm):
    title = StringField(
        "Subject",
        validators=[
            DataRequired(),
            Length(min=5, max=150)
        ]
    )

    category = SelectField(
        "Support Category",
        choices=[
            ("academic", "Academic Support"),
            ("financial", "Financial Support"),
            ("wellbeing", "Wellbeing Support"),
            ("disability", "Disability Support"),
            ("accommodation", "Accommodation Support")
        ],
        validators=[DataRequired()]
    )

    description = TextAreaField(
        "Describe Your Request",
        validators=[
            DataRequired(),
            Length(min=10, max=2000)
        ]
    )

    submit = SubmitField("Submit Support Request")




class CaseStatusForm(FlaskForm):
    status = SelectField(
        "Update Case Status",
        choices=[
            ("new", "New"),
            ("in_progress", "In Progress"),
            ("awaiting_student", "Awaiting Student"),
            ("closed", "Closed")
        ],
        validators=[DataRequired()]
    )

    submit = SubmitField("Update Status")



class CaseAssignmentForm(FlaskForm):
    submit = SubmitField("Assign to Me")
