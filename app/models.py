
from app import db
from datetime import datetime
import secrets
from flask_login import UserMixin


class Suggestion(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    tracking_id = db.Column(
        db.String(8),
        unique=True,
        nullable=False,
        default=lambda: f"{secrets.randbelow(100_000_000):08d}"
    )

    name = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(150), nullable=True)
    category = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)

    status = db.Column(
        db.String(30),
        default="Received",
        nullable=False
    )

    ward = db.Column(db.String(100), nullable=True)
    officer_remark = db.Column(db.Text, nullable=True)
    photo_filename = db.Column(db.String(255), nullable=True)
    ai_priority = db.Column(db.String(20), nullable=True)
    ai_priority_reason = db.Column(db.Text, nullable=True)
    ai_priority_provider = db.Column(db.String(30), nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=datetime.now
    )


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)

    public_user_id = db.Column(db.String(20), unique=True, nullable=True)

    username = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )

    full_name = db.Column(db.String(100), nullable=True)
    mobile_number = db.Column(db.String(16), unique=True, nullable=True)
    # Kept for existing records; authentication and account workflows do not use email.
    email = db.Column(db.String(254), unique=True, nullable=True)

    password_hash = db.Column(db.String(255), nullable=False)

    role = db.Column(db.String(20), nullable=False)

    is_active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    must_change_password = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    failed_login_attempts = db.Column(
        db.Integer,
        default=0,
        nullable=False
    )

    locked_until = db.Column(db.DateTime, nullable=True)
    # Legacy column retained to preserve the existing database schema.
    setup_token_nonce = db.Column(db.String(64), nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=datetime.now
    )


class ActivityLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id", ondelete="SET NULL"),
        nullable=True
    )

    action = db.Column(db.String(100), nullable=False)

    details = db.Column(db.Text, nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=datetime.now
    )


class StatusHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    suggestion_id = db.Column(
        db.Integer,
        db.ForeignKey("suggestion.id", ondelete="CASCADE"),
        nullable=False
    )

    status = db.Column(db.String(30), nullable=False)
    remark = db.Column(db.Text, nullable=True)

    changed_by = db.Column(
        db.Integer,
        db.ForeignKey("user.id", ondelete="SET NULL"),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.now
    )


class SupportTicket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(
        db.String(12),
        unique=True,
        nullable=False,
        default=lambda: f"SUP-{secrets.token_hex(4).upper()}",
    )
    name = db.Column(db.String(100), nullable=False)
    contact = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(254), nullable=True)
    subject = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), default="Open", nullable=False)
    response = db.Column(db.Text, nullable=True)
    resolved_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
