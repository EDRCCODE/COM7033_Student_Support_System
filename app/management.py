"""Confidential notes and account management; no automatic database changes."""
import click
from flask import abort, flash, redirect, render_template, url_for
from datetime import datetime, timezone, timedelta
from sqlalchemy.exc import SQLAlchemyError
from flask_login import current_user, login_required
from .models import db, User, SupportCase, StaffNote, AuditLog, CaseArchive
from .forms import LogoutForm, StaffNoteForm, UserAccessForm, DeleteNoteForm


def register_management(app):
    @app.errorhandler(SQLAlchemyError)
    def database_error(error):
        db.session.rollback()
        app.logger.error("Database operation failed (%s)", type(error).__name__)
        return "Unable to save this change. Please try again.", 503

    @app.after_request
    def secure_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'; form-action 'self'"
        response.headers["Referrer-Policy"] = "same-origin"
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.route("/staff/cases/<int:case_id>/notes", methods=["GET", "POST"])
    @login_required
    def staff_notes(case_id):
        if current_user.role != "staff":
            abort(403)
        case = SupportCase.query.filter_by(id=case_id, assigned_staff_id=current_user.id).first_or_404()
        if db.session.get(CaseArchive, case.id):
            abort(409)
        form = StaffNoteForm()
        if form.validate_on_submit():
            db.session.add(StaffNote(case_id=case.id, staff_user_id=current_user.id, note=form.note.data.strip()))
            db.session.add(AuditLog(actor_user_id=current_user.id, case_id=case.id, action="note_added"))
            db.session.commit()
            flash("Confidential note saved.")
            return redirect(url_for("staff_notes", case_id=case.id))
        return render_template("staff_notes.html", case=case, form=form)

    @app.route("/staff/cases/<int:case_id>/notes/<int:note_id>/delete", methods=["GET", "POST"])
    @login_required
    def delete_staff_note(case_id, note_id):
        """Allow a short correction window; retain case records and audit history."""
        if current_user.role != "staff":
            abort(403)
        case = SupportCase.query.filter_by(id=case_id, assigned_staff_id=current_user.id).first_or_404()
        note = StaffNote.query.filter_by(id=note_id, case_id=case.id,
                                       staff_user_id=current_user.id).first_or_404()
        cutoff = datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(minutes=15)
        if (case.status == "closed" or db.session.get(CaseArchive, case.id)
                or note.created_at.replace(tzinfo=None) < cutoff):
            abort(409)
        form = DeleteNoteForm()
        if form.validate_on_submit():
            if form.confirmation.data != "DELETE":
                form.confirmation.errors.append("Type DELETE exactly to confirm.")
            else:
                # Physical deletion and its audit event commit or roll back together.
                db.session.add(AuditLog(actor_user_id=current_user.id, case_id=case.id,
                                        action=f"note_deleted:{note.id}"))
                db.session.delete(note)
                db.session.commit()
                flash("Recent note deleted. The case and audit history were retained.")
                return redirect(url_for("staff_notes", case_id=case.id))
        return render_template("delete_note.html", case=case, note=note, form=form)

    @app.route("/admin/dashboard")
    @login_required
    def admin_dashboard():
        if current_user.role != "admin":
            abort(403)
        return render_template("admin_dashboard.html", users=User.query.order_by(User.id).all(),
            logs=AuditLog.query.order_by(AuditLog.id.desc()).limit(100).all(),
            form=UserAccessForm(), logout_form=LogoutForm(),
            archive_form=LogoutForm(),
            eligible_cases=SupportCase.query.filter(
                SupportCase.status == "closed",
                SupportCase.updated_at <= datetime.now(timezone.utc) - timedelta(days=365),
                ~SupportCase.id.in_(db.select(CaseArchive.case_id))).all())

    @app.route("/admin/users/<int:user_id>", methods=["POST"])
    @login_required
    def update_user(user_id):
        if current_user.role != "admin":
            abort(403)
        form = UserAccessForm()
        if not form.validate_on_submit():
            abort(400)
        user = db.get_or_404(User, user_id)
        # Prevent self-lockout and role changes that break case ownership/assignment.
        if user.id == current_user.id:
            abort(400)
        if user.role != form.role.data and (user.submitted_cases or user.assigned_cases):
            abort(400)
        old = f"{user.role}:{user.is_active}"
        user.role = form.role.data
        user.is_active = form.active.data == "yes"
        db.session.add(AuditLog(actor_user_id=current_user.id, target_user_id=user.id,
            action=f"access:{old}->{user.role}:{user.is_active}"))
        db.session.commit()
        flash("Account permissions updated.")
        return redirect(url_for("admin_dashboard"))

    @app.route("/admin/cases/<int:case_id>/archive", methods=["POST"])
    @login_required
    def archive_case(case_id):
        if current_user.role != "admin":
            abort(403)
        if not LogoutForm().validate_on_submit():
            abort(400)
        case = db.get_or_404(SupportCase, case_id)
        cutoff = (datetime.now(timezone.utc) - timedelta(days=365)).replace(tzinfo=None)
        if case.status != "closed" or case.updated_at.replace(tzinfo=None) > cutoff:
            abort(400)
        if db.session.get(CaseArchive, case_id):
            abort(409)
        db.session.add(CaseArchive(case_id=case_id, archived_by=current_user.id))
        db.session.add(AuditLog(actor_user_id=current_user.id, case_id=case_id, action="case_archived"))
        db.session.commit()
        flash("Case archived. Records and notes preserved.")
        return redirect(url_for("admin_dashboard"))

    @app.cli.command("init-db")
    def init_db():
        """Add missing tables only. Back up an existing database first."""
        db.create_all()
        click.echo("Missing tables created; existing rows preserved.")

    @app.cli.command("create-admin")
    @click.argument("email")
    @click.password_option(confirmation_prompt=True)
    def create_admin(email, password):
        """Create a new administrator using a hidden password prompt."""
        from email_validator import validate_email, EmailNotValidError
        try:
            email = validate_email(email, check_deliverability=False).normalized.lower()
        except EmailNotValidError as exc:
            raise click.ClickException("Invalid email address") from exc
        if len(password) < 12 or len(password) > 128 or User.query.filter_by(email=email).first():
            raise click.ClickException("Use a new email and a password of 12–128 characters.")
        user = User(email=email, role="admin")
        user.set_password(password)
        db.session.add(user)
        db.session.flush()
        db.session.add(AuditLog(actor_user_id=user.id, target_user_id=user.id, action="admin_bootstrapped"))
        db.session.commit()
        click.echo("Administrator created.")
