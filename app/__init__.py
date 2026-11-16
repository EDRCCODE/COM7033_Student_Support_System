
import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template, flash, redirect, url_for
from sqlalchemy.exc import IntegrityError

from .models import db, User


def create_app():
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")

    app = Flask(__name__)

    secret_key = os.getenv("SECRET_KEY")
    if not secret_key:
        raise RuntimeError("SECRET_KEY is missing from .env")

    app.config["SECRET_KEY"] = secret_key
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///student_support.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

   
    @app.route("/")
    def home():
        return render_template("home.html")

   
    @app.route("/register", methods=["GET", "POST"])
    def register():
        from .forms import RegistrationForm

        form = RegistrationForm()

        if form.validate_on_submit():
            email = form.email.data.strip().lower()

            existing_user = db.session.query(User).filter_by(
                email=email
            ).first()

            if existing_user:
                form.email.errors.append(
                    "Registration could not be completed with this email."
                )
            else:
                user = User(
                    email=email,
                    role="student"
                )

                user.set_password(form.password.data)
                db.session.add(user)

                try:
                    db.session.commit()
                except IntegrityError:
                    db.session.rollback()
                    form.email.errors.append(
                        "Registration could not be completed with this email."
                    )
                else:
                    flash("Student account created successfully.")
                    return redirect(url_for("register"))

        return render_template("register.html", form=form)


    return app

