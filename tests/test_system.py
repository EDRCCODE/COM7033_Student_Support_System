import re
import pytest
from app import create_app
from app.models import db, User, SupportCase, StaffNote, AuditLog

PASSWORD = 'Fictional-test-password-123'

@pytest.fixture
def app(tmp_path):
    app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only-key',
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///' + str(tmp_path / 'test.db')})
    with app.app_context():
        db.create_all()
        for role in ['student', 'student', 'staff', 'staff', 'admin']:
            user = User(email=f'user{User.query.count()+1}@example.com', role=role)
            user.set_password(PASSWORD)
            db.session.add(user)
            db.session.commit()
        db.session.add_all([
            SupportCase(student_id=1, assigned_staff_id=3, title='Private first case', category='academic', description='First student private description'),
            SupportCase(student_id=2, title='Private second case', category='other', description='Second student private description')])
        db.session.commit()
    yield app
    with app.app_context():
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

def token(client, path):
    response = client.get(path)
    assert response.status_code == 200
    return re.search(rb'name="csrf_token"[^>]*value="([^"]+)"', response.data)[1].decode()

def login(client, uid):
    return client.post('/login', data={'email': f'user{uid}@example.com', 'password': PASSWORD, 'csrf_token': token(client, '/login')})

def test_registration_hash_role_and_duplicate(client, app):
    data = dict(email='new@example.com', password=PASSWORD, confirm_password=PASSWORD, role='admin', csrf_token=token(client, '/register'))
    assert client.post('/register', data=data).status_code == 302
    with app.app_context():
        user = User.query.filter_by(email='new@example.com').one()
        assert user.role == 'student' and user.password_hash != PASSWORD and user.check_password(PASSWORD)
    assert b'could not be completed' in client.post('/register', data=data).data

@pytest.mark.parametrize('uid,path', [(1,'/dashboard'),(3,'/staff/dashboard'),(5,'/admin/dashboard')])
def test_role_login(client, uid, path):
    assert login(client, uid).location.endswith(path)
    assert client.get(path).status_code == 200

def test_invalid_login_and_logout(client):
    assert b'Invalid email or password' in client.post('/login', data=dict(email="' OR 1=1 --", password='wrong', csrf_token=token(client, '/login'))).data or client.get('/dashboard').status_code == 302
    login(client, 1)
    assert client.post('/logout', data={'csrf_token': token(client, '/dashboard')}).status_code == 302
    assert client.get('/dashboard').status_code == 302
    assert client.get('/logout').status_code == 405

@pytest.mark.parametrize('uid,path', [(1,'/staff/dashboard'),(1,'/admin/dashboard'),(3,'/admin/dashboard'),(3,'/dashboard'),(5,'/staff/dashboard')])
def test_role_denials(client, uid, path):
    login(client, uid)
    assert client.get(path).status_code == 403

def test_student_isolation_and_creation(client, app):
    login(client,1)
    data=client.get('/cases').data
    assert b'Private first case' in data and b'Private second case' not in data
    assert client.post('/cases/new',data=dict(title='Other request',category='other',description='A sufficiently detailed request',csrf_token=token(client,'/cases/new'))).status_code==302
    with app.app_context():
        assert SupportCase.query.count()==3
        assert AuditLog.query.filter_by(action='case_created').count()==1

def test_notes_privacy_escape_and_audit(client, app):
    login(client,3)
    secret='<script>alert("confidential")</script>'
    assert client.post('/staff/cases/1/notes',data={'note':secret,'csrf_token':token(client,'/staff/cases/1/notes')}).status_code==302
    page=client.get('/staff/cases/1/notes').data
    assert b'&lt;script&gt;' in page and b'<script>' not in page
    with app.app_context():
        assert StaffNote.query.count()==1
        assert AuditLog.query.filter_by(action='note_added').count()==1
        assert all('confidential' not in x.action for x in AuditLog.query.all())
    student=app.test_client(); login(student,1)
    assert b'confidential' not in student.get('/cases').data
    assert student.get('/staff/cases/1/notes').status_code==403
    staff=app.test_client(); login(staff,4)
    assert staff.get('/staff/cases/1/notes').status_code==404
    admin=app.test_client(); login(admin,5)
    assert admin.get('/staff/cases/1/notes').status_code==403
    assert b'First student private description' not in admin.get('/admin/dashboard').data

@pytest.mark.parametrize('note', ['', '   ', 'x'*2001])
def test_invalid_note(client, app, note):
    login(client,3)
    assert client.post('/staff/cases/1/notes',data={'note':note,'csrf_token':token(client,'/staff/cases/1/notes')}).status_code==200
    with app.app_context(): assert StaffNote.query.count()==0

def test_status_assignment_audit_and_repeated_claim(client, app):
    login(client,3); csrf=token(client,'/staff/dashboard')
    assert client.post('/staff/cases/1/status',data={'status':'closed','csrf_token':csrf}).status_code==302
    assert client.post('/staff/cases/1/status',data={'status':'invalid','csrf_token':csrf}).status_code==400
    assert client.post('/staff/cases/2/status',data={'status':'closed','csrf_token':csrf}).status_code==404
    assert client.post('/staff/cases/2/assign',data={'csrf_token':csrf}).status_code==302
    other=app.test_client(); login(other,4)
    assert other.post('/staff/cases/2/assign',data={'csrf_token':token(other,'/staff/dashboard')}).status_code==404
    with app.app_context():
        assert db.session.get(SupportCase,1).status=='closed'
        assert db.session.get(SupportCase,2).assigned_staff_id==3
        assert AuditLog.query.count()==2

@pytest.mark.parametrize('path', ['/staff/cases/1/status','/staff/cases/2/assign','/staff/cases/1/notes','/admin/users/2','/logout'])
def test_missing_csrf(client, path):
    login(client,5 if '/admin/' in path else 3)
    assert client.post(path).status_code==400

@pytest.mark.parametrize('path', ['/dashboard','/staff/dashboard','/admin/dashboard','/staff/cases/1/notes'])
def test_anonymous(client,path):
    assert client.get(path).status_code==302

def test_admin_permissions_disable_session_and_protections(client, app):
    student=app.test_client(); login(student,2)
    login(client,5); csrf=token(client,'/admin/dashboard')
    assert client.post('/admin/users/2',data=dict(role='student',active='no',csrf_token=csrf)).status_code==302
    assert student.get('/dashboard').status_code==302
    assert student.post('/login',data=dict(email='user2@example.com',password=PASSWORD,csrf_token=token(student,'/login'))).status_code==200
    assert client.post('/admin/users/5',data=dict(role='student',active='no',csrf_token=csrf)).status_code==400
    assert client.post('/admin/users/3',data=dict(role='student',active='yes',csrf_token=csrf)).status_code==400
    assert client.post('/admin/users/4',data=dict(role='admin',active='yes',csrf_token=csrf)).status_code==302
    assert client.post('/admin/users/4',data=dict(role='hacker',active='yes',csrf_token=csrf)).status_code==400
    with app.app_context():
        assert AuditLog.query.filter_by(target_user_id=2).count()==1
        assert db.session.get(User,4).role=='admin'

def test_security_headers_and_size(client):
    response=client.get('/')
    assert response.headers['Cache-Control']=='no-store'
    assert response.headers['X-Content-Type-Options']=='nosniff'
    assert 'frame-ancestors' in response.headers['Content-Security-Policy']
    assert client.post('/login',data={'password':'x'*70000}).status_code==413

def test_init_db_preserves_records_and_admin_cli(app):
    runner=app.test_cli_runner()
    assert runner.invoke(args=['init-db']).exit_code==0
    result=runner.invoke(args=['create-admin','bootstrap@example.com'],input=PASSWORD+'\n'+PASSWORD+'\n')
    assert result.exit_code==0, result.output
    with app.app_context():
        assert SupportCase.query.count()==2 and User.query.count()==6
        assert User.query.filter_by(email='bootstrap@example.com').one().role=='admin'


def test_retention_archive_and_access(client, app):
    from datetime import datetime, timedelta
    from app.models import CaseArchive
    with app.app_context():
        case=db.session.get(SupportCase,1)
        case.status='closed'
        case.updated_at=datetime.now()-timedelta(days=366)
        db.session.commit()
    login(client,5); csrf=token(client,'/admin/dashboard')
    assert client.post('/admin/cases/2/archive',data={'csrf_token':csrf}).status_code==400
    assert client.post('/admin/cases/1/archive',data={'csrf_token':csrf}).status_code==302
    assert client.post('/admin/cases/1/archive',data={'csrf_token':csrf}).status_code==409
    with app.app_context():
        assert db.session.get(CaseArchive,1) is not None
        assert SupportCase.query.count()==2
        assert AuditLog.query.filter_by(action='case_archived').count()==1
    staff=app.test_client(); login(staff,3)
    assert staff.get('/staff/cases/1/notes').status_code==409
    assert staff.post('/staff/cases/1/status',data={'csrf_token':token(staff,'/staff/dashboard'),'status':'new'}).status_code==409
    student=app.test_client();login(student,1)
    assert b'Private first case' in student.get('/cases').data
    assert student.post('/admin/cases/2/archive',data={'csrf_token':token(student,'/dashboard')}).status_code==403


def test_invalid_password(client):
    response=client.post('/login',data={'email':'user1@example.com','password':'wrong','csrf_token':token(client,'/login')})
    assert b'Invalid email or password' in response.data
    assert client.get('/dashboard').status_code==302


def test_student_mutation_denials(client, app):
    login(client,1);csrf=token(client,'/dashboard')
    for path,data in [('/staff/cases/1/status',{'status':'closed'}),('/staff/cases/2/assign',{}),('/staff/cases/1/notes',{'note':'secret'}),('/admin/users/1',{'role':'admin','active':'yes'})]:
        assert client.post(path,data=dict(data,csrf_token=csrf)).status_code==403
    with app.app_context():
        assert db.session.get(User,1).role=='student'
        assert db.session.get(SupportCase,1).status=='new'
        assert StaffNote.query.count()==0


def test_csrf_invalid_and_cross_session(client, app):
    csrf=token(client,'/login')
    other=app.test_client()
    assert other.post('/login',data={'csrf_token':csrf}).status_code==400
    assert client.post('/register',data={'csrf_token':'forged'}).status_code==400


def test_backup_restore_preserves_records(app, tmp_path):
    import sqlite3
    source=sqlite3.connect(str(tmp_path/'test.db'))
    backup=sqlite3.connect(str(tmp_path/'backup.db'))
    source.backup(backup)
    backup.close();source.close()
    restored=sqlite3.connect(str(tmp_path/'restored.db'))
    backup=sqlite3.connect(str(tmp_path/'backup.db'))
    backup.backup(restored)
    assert restored.execute('select count(*) from users').fetchone()[0]==5
    assert restored.execute('select count(*) from support_cases').fetchone()[0]==2
    assert restored.execute('pragma integrity_check').fetchone()[0]=='ok'
    backup.close();restored.close()

@pytest.mark.parametrize('status',['new','in_progress','awaiting_student','closed'])
def test_all_statuses(client,app,status):
    login(client,3)
    assert client.post('/staff/cases/1/status',data={'status':status,'csrf_token':token(client,'/staff/dashboard')}).status_code==302
    with app.app_context(): assert db.session.get(SupportCase,1).status==status

@pytest.mark.parametrize('category',['academic','financial','wellbeing','disability','accommodation','other'])
def test_all_categories(client,app,category):
    login(client,1)
    assert client.post('/cases/new',data={'title':'Valid subject','description':'Valid description for request','category':category,'csrf_token':token(client,'/cases/new')}).status_code==302
    with app.app_context(): assert SupportCase.query.order_by(SupportCase.id.desc()).first().category==category


def test_invalid_case_and_registration(client,app):
    assert client.post('/register',data={'email':'bad-email','password':'short','confirm_password':'mismatch','csrf_token':token(client,'/register')}).status_code==200
    login(client,1)
    assert client.post('/cases/new',data={'title':'bad','description':'tiny','category':'forged','csrf_token':token(client,'/cases/new')}).status_code==200
    with app.app_context(): assert User.query.count()==5 and SupportCase.query.count()==2


def test_concurrent_assignment(app):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    clients=[app.test_client(),app.test_client()]
    for client,uid in zip(clients,[3,4]): login(client,uid)
    tokens=[token(client,'/staff/dashboard') for client in clients]
    barrier=Barrier(2)
    def claim(index):
        barrier.wait(timeout=5)
        return clients[index].post('/staff/cases/2/assign',data={'csrf_token':tokens[index]}).status_code
    with ThreadPoolExecutor(max_workers=2) as pool:
        statuses=list(pool.map(claim,[0,1]))
    assert sorted(statuses)==[302,404]
    with app.app_context():
        assert db.session.get(SupportCase,2).assigned_staff_id in [3,4]
        assert AuditLog.query.filter_by(case_id=2,action='case_assigned').count()==1


def test_transaction_rollback_on_failure(client,app,monkeypatch):
    from sqlalchemy.exc import SQLAlchemyError
    login(client,3);csrf=token(client,'/staff/cases/1/notes')
    def fail(): raise SQLAlchemyError('private database diagnostic')
    with monkeypatch.context() as patch:
        patch.setattr(db.session,'commit',fail)
        response=client.post('/staff/cases/1/notes',data={'note':'Must not be saved','csrf_token':csrf})
        assert response.status_code==503 and b'private database diagnostic' not in response.data
    with app.app_context():
        assert StaffNote.query.count()==0 and AuditLog.query.count()==0

@pytest.fixture
def recent_note(app):
    with app.app_context():
        note=StaffNote(case_id=1,staff_user_id=3,note='Fictional correction test only')
        db.session.add(note); db.session.commit()
        return note.id


def test_note_deletion_confirmation_and_audit(client,app,recent_note):
    login(client,3)
    path=f'/staff/cases/1/notes/{recent_note}/delete'
    csrf=token(client,path)
    # GET and a mistaken confirmation must never delete anything.
    assert client.post(path,data={'csrf_token':csrf,'confirmation':'no'}).status_code==200
    with app.app_context(): assert db.session.get(StaffNote,recent_note) is not None
    assert client.post(path,data={'csrf_token':csrf,'confirmation':'DELETE'}).status_code==302
    with app.app_context():
        assert db.session.get(StaffNote,recent_note) is None
        assert SupportCase.query.count()==2
        log=AuditLog.query.filter_by(action=f'note_deleted:{recent_note}').one()
        assert log.actor_user_id==3 and log.case_id==1
        assert 'Fictional' not in log.action
    assert client.get(path).status_code==404


@pytest.mark.parametrize('uid,expected',[(1,403),(4,404),(5,403)])
def test_note_deletion_access(client,app,recent_note,uid,expected):
    login(client,uid)
    path=f'/staff/cases/1/notes/{recent_note}/delete'
    assert client.get(path).status_code==expected
    csrf=token(client, '/admin/dashboard' if uid==5 else '/dashboard' if uid==1 else '/staff/dashboard')
    assert client.post(path,data={'csrf_token':csrf,'confirmation':'DELETE'}).status_code==expected
    with app.app_context(): assert db.session.get(StaffNote,recent_note) is not None


@pytest.mark.parametrize('protection',['old','closed','archived','different_author'])
def test_note_deletion_retention(client,app,recent_note,protection):
    from datetime import datetime,timedelta
    from app.models import CaseArchive
    with app.app_context():
        if protection=='old': db.session.get(StaffNote,recent_note).created_at=datetime.now()-timedelta(minutes=16)
        if protection=='closed': db.session.get(SupportCase,1).status='closed'
        if protection=='archived': db.session.add(CaseArchive(case_id=1,archived_by=5))
        if protection=='different_author': db.session.get(StaffNote,recent_note).staff_user_id=4
        db.session.commit()
    login(client,3)
    path=f'/staff/cases/1/notes/{recent_note}/delete'
    csrf=token(client,'/staff/dashboard')
    assert client.post(path,data={'csrf_token':csrf,'confirmation':'DELETE'}).status_code==(404 if protection=='different_author' else 409)
    with app.app_context(): assert db.session.get(StaffNote,recent_note) is not None


def test_note_delete_csrf_and_rollback(client,app,recent_note,monkeypatch):
    from sqlalchemy.exc import SQLAlchemyError
    path=f'/staff/cases/1/notes/{recent_note}/delete'
    assert client.get(path).status_code==302
    login(client,3)
    assert client.post(path,data={'confirmation':'DELETE'}).status_code==400
    csrf=token(client,path)
    def fail(): raise SQLAlchemyError('private diagnostic')
    with monkeypatch.context() as patch:
        patch.setattr(db.session,'commit',fail)
        assert client.post(path,data={'csrf_token':csrf,'confirmation':'DELETE'}).status_code==503
    with app.app_context():
        assert db.session.get(StaffNote,recent_note) is not None
        assert AuditLog.query.filter_by(action=f'note_deleted:{recent_note}').count()==0
