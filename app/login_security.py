"""Persistent SQLite login throttling, independent of browser cookies.

Five failures for an email/source pair, or 30 for a source across emails,
within 15 minutes cause a 15-minute restriction. Other sources are not
account-locked. Counters are atomic SQLite UPSERTs shared across workers.
"""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from hmac import new as hmac_new
from math import ceil

from flask import current_app, request
from sqlalchemy import case, or_, delete
from sqlalchemy.dialects.sqlite import insert

from .models import db, LoginThrottle, AuditLog

WINDOW = timedelta(minutes=15)
LOCK = timedelta(minutes=15)


def now_utc():
    # SQLite returns naive datetimes; use naive UTC consistently for comparisons.
    return datetime.now(timezone.utc).replace(tzinfo=None)


def buckets(email):
    # Never trust client-supplied X-Forwarded-For without a configured trusted proxy.
    source = request.remote_addr or "unknown-source"
    key = current_app.config["SECRET_KEY"].encode()
    def digest(value):
        return hmac_new(key, value.encode(), sha256).hexdigest()
    return [(digest("pair:" + source + ":" + email), 5),
            (digest("source:" + source), 30)]


def retry_after(email, now):
    waits = []
    for bucket, _ in buckets(email):
        row = db.session.get(LoginThrottle, bucket)
        if row and row.locked_until and row.locked_until > now:
            waits.append(ceil((row.locked_until - now).total_seconds()))
    return max(waits, default=0)


def record_failure(email, now):
    # Expired entries are unnecessary; opportunistic cleanup limits retention.
    db.session.execute(delete(LoginThrottle).where(
        LoginThrottle.window_started <= now - WINDOW,
        or_(LoginThrottle.locked_until.is_(None), LoginThrottle.locked_until <= now)))
    for bucket, limit in buckets(email):
        statement = insert(LoginThrottle).values(
            bucket=bucket, failures=1, window_started=now, locked_until=None)
        reset = LoginThrottle.window_started <= now - WINDOW
        count = case((reset, 1), else_=LoginThrottle.failures + 1)
        locked = case(
            (LoginThrottle.locked_until > now, LoginThrottle.locked_until),
            (count >= limit, now + LOCK), else_=None)
        db.session.execute(statement.on_conflict_do_update(
            index_elements=[LoginThrottle.bucket],
            set_={"failures": count,
                  "window_started": case((reset, now), else_=LoginThrottle.window_started),
                  "locked_until": locked}))
    # New data must be fetched after the SQL expressions update counters.
    db.session.expire_all()
    wait = retry_after(email, now)
    if wait:
        # Do not reveal submitted identifiers, IPs, passwords or account existence.
        db.session.add(AuditLog(action="login_temporarily_restricted"))
    db.session.commit()
    return wait


def clear_pair(email):
    # Successful authentication resets this pair, not the source-wide failure budget.
    bucket, _ = buckets(email)[0]
    db.session.execute(delete(LoginThrottle).where(LoginThrottle.bucket == bucket))
    db.session.commit()
