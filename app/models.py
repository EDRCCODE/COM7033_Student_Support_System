
from datetime import datetime, timezone

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


db = SQLAlchemy()


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    email = db.Column(
        db.String(255),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    role = db.Column(
        db.String(20),
        nullable=False,
        default="student"
    )

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class SupportCase(db.Model):
    __tablename__ = "support_cases"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    assigned_staff_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    category = db.Column(
        db.String(50),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="new"
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    student = db.relationship(
        "User",
        foreign_keys=[student_id],
        backref="submitted_cases"
    )

    assigned_staff = db.relationship(
        "User",
        foreign_keys=[assigned_staff_id],
        backref="assigned_cases"
    )


class StaffNote(db.Model):
    __tablename__ = "staff_notes"
    id = db.Column(db.Integer, primary_key=True)
    case_id = db.Column(db.Integer, db.ForeignKey("support_cases.id"), nullable=False)
    staff_user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    note = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    case = db.relationship("SupportCase", backref="notes")


class AuditLog(db.Model):
    __tablename__ = "audit_logs"
    id = db.Column(db.Integer, primary_key=True)
    actor_user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    case_id = db.Column(db.Integer, db.ForeignKey("support_cases.id"))
    target_user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    action = db.Column(db.String(150), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))


class CaseArchive(db.Model):
    """Separate archive marker avoids altering existing support_cases columns."""
    __tablename__ = "case_archives"
    case_id = db.Column(db.Integer, db.ForeignKey("support_cases.id"), primary_key=True)
    archived_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    archived_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))


class LoginThrottle(db.Model):
    """Short-lived, pseudonymous counters; never store submitted passwords."""
    __tablename__ = "login_throttles"
    bucket = db.Column(db.String(64), primary_key=True)
    failures = db.Column(db.Integer, nullable=False)
    window_started = db.Column(db.DateTime, nullable=False)
    locked_until = db.Column(db.DateTime, nullable=True)
