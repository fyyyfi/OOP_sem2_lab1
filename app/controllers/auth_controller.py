import logging
import hashlib
from app.models.user import UserDAO
from app.core.session import create_session, delete_session

logger = logging.getLogger(__name__)

user_dao = UserDAO()

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def login_get(handler, session, session_id, **kwargs):
    if session:
        handler.send_redirect('/')
        return
    from app.core.template import render
    html = render('login.html', error=None)
    handler.send_html(html)

def login_post(handler, session, session_id, **kwargs):
    from app.core.template import render
    body = handler._parse_body()
    username = body.get('username', '').strip()
    password = body.get('password', '').strip()

    user = user_dao.find_by_username(username)
    if user and user.check_password(hash_password(password)):
        session_data = {
            'user_id': user.id,
            'username': user.username,
            'role': user.role,
            'full_name': user.full_name
        }
        new_session_id = create_session(session_data)
        logger.info(f"User logged in: {username}")
        handler.send_redirect_with_cookie('/', new_session_id)
    else:
        logger.warning(f"Failed login attempt: {username}")
        html = render('login.html', error='Невірний логін або пароль')
        handler.send_html(html, 401)

def logout_get(handler, session, session_id, **kwargs):
    if session_id:
        delete_session(session_id)
    handler.send_delete_cookie('/login')

def register_get(handler, session, session_id, **kwargs):
    if session:
        handler.send_redirect('/')
        return
    from app.core.template import render
    html = render('register.html', error=None)
    handler.send_html(html)

def register_post(handler, session, session_id, **kwargs):
    from app.core.template import render
    body = handler._parse_body()
    
    username = body.get('username', '').strip()
    password = body.get('password', '').strip()
    full_name = body.get('full_name', '').strip()
    
    role = 'tenant'

    if not username or not password or not full_name:
        html = render('register.html', error='Заповніть всі поля')
        handler.send_html(html, 400)
        return

    if user_dao.find_by_username(username):
        html = render('register.html', error='Користувач з таким логіном вже існує')
        handler.send_html(html, 400)
        return

    user_dao.create(username, hash_password(password), role, full_name)
    logger.info(f"New user registered: {username}")
    handler.send_redirect('/login')