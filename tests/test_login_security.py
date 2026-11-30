"""Exercise real CSRF-protected login requests with a controlled UTC clock."""
from datetime import datetime, timedelta

import pytest

from test_system import app, client, token, PASSWORD
from app.models import db, LoginThrottle, AuditLog
from app import login_security


@pytest.fixture
def clock(monkeypatch):
    value = [datetime(2026, 11, 30, 12)]
    monkeypatch.setattr(login_security, 'now_utc', lambda: value[0])
    return value


def attempt(client, csrf, email='user1@example.com', password='wrong', source='127.0.0.1', **kwargs):
    return client.post('/login', data={'email':email, 'password':password, 'csrf_token':csrf},
                       environ_overrides={'REMOTE_ADDR':source}, **kwargs)


def test_fifth_failure_blocks_correct_password_and_audits(client,app,clock):
    csrf=token(client,'/login')
    for _ in range(4): assert attempt(client,csrf).status_code==200
    result=attempt(client,csrf)
    assert result.status_code==429 and result.headers['Retry-After']=='900'
    assert b'Too many login attempts' in result.data
    assert attempt(client,csrf,password=PASSWORD).status_code==429
    assert client.get('/dashboard').status_code==302
    with app.app_context():
        assert AuditLog.query.filter_by(action='login_temporarily_restricted').count()==1
        assert LoginThrottle.query.count()==2
        assert all('user1' not in row.bucket and 'wrong' not in row.bucket for row in LoginThrottle.query.all())


def test_expiry_and_blocked_requests_do_not_extend_lock(client,clock):
    csrf=token(client,'/login')
    for _ in range(5): attempt(client,csrf)
    clock[0]+=timedelta(minutes=10)
    assert attempt(client,csrf).headers['Retry-After']=='300'
    clock[0]+=timedelta(minutes=5)
    assert attempt(client,csrf,password=PASSWORD).status_code==302


def test_cookies_and_spoofed_forwarded_header_cannot_bypass(client,app,clock):
    csrf=token(client,'/login')
    for _ in range(5): attempt(client,csrf)
    other=app.test_client(); csrf2=token(other,'/login')
    assert attempt(other,csrf2,headers={'X-Forwarded-For':'203.0.113.99'}).status_code==429
    assert attempt(other,csrf2,password=PASSWORD,source='203.0.113.2').status_code==302


def test_success_resets_pair_but_not_source(client,app,clock):
    csrf=token(client,'/login')
    for _ in range(4): attempt(client,csrf)
    assert attempt(client,csrf,password=PASSWORD).status_code==302
    for _ in range(4): assert attempt(client,csrf).status_code==200
    with app.app_context():
        assert sorted(row.failures for row in LoginThrottle.query.all())==[4,8]


def test_old_failures_fall_outside_window(client,clock):
    csrf=token(client,'/login')
    for _ in range(4): attempt(client,csrf)
    clock[0]+=timedelta(minutes=16)
    assert attempt(client,csrf).status_code==200
    assert attempt(client,csrf,password=PASSWORD).status_code==302


def test_source_limit_across_unknown_accounts(client,clock):
    csrf=token(client,'/login')
    for index in range(29):
        assert attempt(client,csrf,email=f'unknown{index}@example.com').status_code==200
    assert attempt(client,csrf,email='unknown30@example.com').status_code==429
    assert attempt(client,csrf,email='user2@example.com',password=PASSWORD).status_code==429


@pytest.mark.parametrize('email',['USER1@example.com','unknown@example.com','user2@example.com'])
def test_normalisation_unknown_disabled_share_policy(client,app,clock,email):
    if email=='user2@example.com':
        from app.models import User
        with app.app_context():
            db.session.get(User,2).is_active=False;db.session.commit()
    csrf=token(client,'/login')
    for _ in range(5): response=attempt(client,csrf,email=email)
    assert response.status_code==429
    assert b'account exists' not in response.data


def test_csrf_failure_does_not_create_counter(client,app,clock):
    assert client.post('/login',data={'email':'user1@example.com','password':'wrong'}).status_code==400
    with app.app_context(): assert LoginThrottle.query.count()==0


def test_recreated_app_retains_block(client,app,clock):
    from app import create_app
    csrf=token(client,'/login')
    for _ in range(5): attempt(client,csrf)
    restarted=create_app({'TESTING':True,'SECRET_KEY':'test-only-key',
        'SQLALCHEMY_DATABASE_URI':app.config['SQLALCHEMY_DATABASE_URI']})
    new_client=restarted.test_client()
    assert attempt(new_client,token(new_client,'/login'),password=PASSWORD).status_code==429


def test_atomic_parallel_failure_counters(app,clock):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    barrier=Barrier(5)
    def fail(_):
        with app.test_request_context('/login',environ_base={'REMOTE_ADDR':'198.51.100.1'}):
            barrier.wait(timeout=5)
            return login_security.record_failure('fictional@example.com',clock[0])
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(fail,range(5)))
    with app.app_context():
        rows=LoginThrottle.query.all()
        assert len(rows)==2 and all(row.failures==5 for row in rows)
        assert sum(row.locked_until is not None for row in rows)==1
