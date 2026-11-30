
import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template, flash, redirect, url_for,abort, make_response
from sqlalchemy.exc import IntegrityError
from flask_login import LoginManager, login_user, login_required, logout_user, current_user

from .models import db, User, CaseArchive


def create_app(test_config=None):
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")

    app = Flask(__name__)

    secret_key = os.getenv("SECRET_KEY")
    if not secret_key and test_config is None:
        raise RuntimeError("SECRET_KEY is missing from .env")

    app.config["SECRET_KEY"] = secret_key
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///student_support.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax", MAX_CONTENT_LENGTH=65536)
    if test_config is not None:
        app.config.update(test_config)

    from flask_wtf.csrf import CSRFProtect
    CSRFProtect(app)
    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = "login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        try:
            user = db.session.get(User, int(user_id))
            return user if user and user.is_active else None
        except (TypeError, ValueError):
            return None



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




    from werkzeug.security import generate_password_hash, check_password_hash
    # Equal-cost password work for unknown/disabled users reduces timing differences.
    dummy_login_hash = generate_password_hash("non-account-dummy-password")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        from .forms import LoginForm

        form = LoginForm()

        if form.validate_on_submit():
            email = form.email.data.strip().lower()

            from .login_security import now_utc, retry_after, record_failure, clear_pair

            def restricted(wait):
                flash("Too many login attempts. Please try again later.")
                response = make_response(render_template("login.html", form=form), 429)
                response.headers["Retry-After"] = str(wait)
                return response

            now = now_utc()
            wait = retry_after(email, now)
            if wait:
                return restricted(wait)

            user = db.session.query(User).filter_by(email=email).first()
            eligible = user is not None and user.is_active and user.role in ("student", "staff", "admin")
            password_ok = check_password_hash(
                user.password_hash if eligible else dummy_login_hash, form.password.data)

            if eligible and password_ok:
                # Recheck after password work in case another request imposed a block.
                db.session.expire_all()
                wait = retry_after(email, now_utc())
                if wait:
                    return restricted(wait)
                clear_pair(email)
                login_user(user)

                if user.role == "admin":
                    return redirect(url_for("admin_dashboard"))

                if user.role == "staff":
                    return redirect(url_for("staff_dashboard"))

                return redirect(url_for("student_dashboard"))

            wait = record_failure(email, now_utc())
            if wait:
                return restricted(wait)
            flash("Invalid email or password.")

        return render_template("login.html", form=form)

    @app.route("/dashboard")
    @login_required
    def student_dashboard():
        if current_user.role != "student":
            abort(403)

        from .forms import LogoutForm

        logout_form = LogoutForm()

        return render_template(
            "dashboard.html",
            logout_form=logout_form
        )



    @app.route("/logout", methods=["POST"])
    @login_required
    def logout():
        from .forms import LogoutForm

        form = LogoutForm()

        if not form.validate_on_submit():
            return "Invalid logout request.", 400

        logout_user()
        flash("You have been logged out.")
        return redirect(url_for("login"))



    @app.route("/cases/new", methods=["GET", "POST"])
    @login_required
    def new_case():
        from .forms import SupportCaseForm
        from .models import SupportCase
        from sqlalchemy.exc import SQLAlchemyError

        if current_user.role != "student":
            abort(403)

        form = SupportCaseForm()

        if form.validate_on_submit():
            support_case = SupportCase(
                student_id=current_user.id,
                title=form.title.data.strip(),
                category=form.category.data,
                description=form.description.data.strip()
            )

            db.session.add(support_case)
            db.session.flush()
            from .models import AuditLog
            db.session.add(AuditLog(actor_user_id=current_user.id, case_id=support_case.id, action="case_created"))

            try:
                db.session.commit()
            except SQLAlchemyError:
                db.session.rollback()
                flash("Unable to save your request. Please try again.")
            else:
                flash("Support request submitted successfully.")
                return redirect(url_for("student_dashboard"))

        return render_template("new_case.html", form=form)


    @app.route("/cases", methods=["GET"])
    @login_required
    def my_cases():
        from .models import SupportCase

        if current_user.role != "student":
            abort(403)

        cases = (
            db.session.query(SupportCase)
            .filter_by(student_id=current_user.id)
            .order_by(SupportCase.created_at.desc())
            .all()
        )

        return render_template("my_cases.html", cases=cases)


    @app.route("/staff/dashboard", methods=["GET"])
    @login_required
    def staff_dashboard():
        from flask import abort
        from flask_login import current_user
        from .forms import LogoutForm, CaseStatusForm, CaseAssignmentForm
        if current_user.role != "staff":
            abort(403)

        logout_form = LogoutForm()
        status_form = CaseStatusForm()
        assignment_form = CaseAssignmentForm()
        from .models import SupportCase

        cases = (
            SupportCase.query
            .filter_by(assigned_staff_id=current_user.id)
            .filter(~SupportCase.id.in_(db.select(CaseArchive.case_id)))
            .order_by(SupportCase.created_at.desc())
            .all()
        )

        unassigned_cases = (
            SupportCase.query
            .filter_by(assigned_staff_id=None)
            .order_by(SupportCase.created_at.desc())
            .all()
        )




        return render_template(
            "staff_dashboard.html",
            logout_form=logout_form,
            status_form=status_form,
            assignment_form=assignment_form,
            cases=cases,
            unassigned_cases=unassigned_cases
        )








    @app.route("/staff/cases/<int:case_id>/status", methods=["POST"])
    @login_required
    def update_case_status(case_id):
        from flask import abort, flash, redirect, url_for
        from flask_login import current_user
        from .forms import CaseStatusForm
        from .models import SupportCase, db

        if current_user.role != "staff":
            abort(403)

        case = SupportCase.query.filter_by(
            id=case_id,
            assigned_staff_id=current_user.id
        ).first_or_404()

        form = CaseStatusForm()

        if not form.validate_on_submit():
            abort(400)

        from .models import AuditLog
        db.session.add(AuditLog(actor_user_id=current_user.id, case_id=case.id,
                                action=f"status:{case.status}->{form.status.data}"))
        if db.session.get(CaseArchive, case.id):
            abort(409)
        case.status = form.status.data
        db.session.commit()

        flash("Case status updated successfully.")
        return redirect(url_for("staff_dashboard"))


    @app.route("/staff/cases/<int:case_id>/assign", methods=["POST"])
    @login_required
    def assign_case(case_id):
        from flask import abort, flash, redirect, url_for
        from flask_login import current_user
        from sqlalchemy import update
        from .forms import CaseAssignmentForm
        from .models import db, SupportCase

        if current_user.role != "staff":
            abort(403)

        form = CaseAssignmentForm()

        if not form.validate_on_submit():
            abort(400)

        result = db.session.execute(
            update(SupportCase)
            .where(
                SupportCase.id == case_id,
                SupportCase.assigned_staff_id.is_(None)
            )
            .values(assigned_staff_id=current_user.id)
        )

        if result.rowcount != 1:
            db.session.rollback()
            abort(404)

        from .models import AuditLog
        db.session.add(AuditLog(actor_user_id=current_user.id, case_id=case_id, action="case_assigned"))
        db.session.commit()

        flash("Support case assigned successfully.")
        return redirect(url_for("staff_dashboard"))


    from .management import register_management
    register_management(app)

    return app