from app.models.request import RequestDAO
from app.core.template import render
import logging

logger = logging.getLogger(__name__)

request_dao = RequestDAO()


def requests_list(handler, session, session_id, **kwargs):
    if session['role'] == 'tenant':
        rows = request_dao.get_by_tenant(session['user_id'])
    else:
        rows = request_dao.get_all()
    html = render('requests/list.html', requests=rows, session=session)
    handler.send_html(html)


def request_new_get(handler, session, session_id, **kwargs):
    if session['role'] != 'tenant':
        handler.send_redirect('/requests')
        return
    html = render('requests/form.html', request=None,
                  error=None, session=session)
    handler.send_html(html)


def request_new_post(handler, session, session_id, **kwargs):
    if session['role'] != 'tenant':
        handler.send_redirect('/requests')
        return
    body = handler._parse_body()
    work_type = body.get('work_type', '').strip()
    work_volume = body.get('work_volume', '').strip()
    preferred_time = body.get('preferred_time', '').strip()

    if not work_type or not work_volume or not preferred_time:
        html = render('requests/form.html', request=None,
                      error='Заповніть всі поля', session=session)
        handler.send_html(html, 400)
        return

    request_dao.create(session['user_id'], work_type,
                      work_volume, preferred_time)
    logger.info(f"New request created by user {session['user_id']}")
    handler.send_redirect('/requests')


def request_edit_get(handler, session, session_id, id, **kwargs):
    req = request_dao.get_by_id(int(id))
    if not req:
        handler.send_html('<h1>404</h1>', 404)
        return
    if session['role'] == 'tenant' and req['tenant_id'] != session['user_id']:
        handler.send_redirect('/requests')
        return
    html = render('requests/form.html', request=req,
                  error=None, session=session)
    handler.send_html(html)


def request_edit_post(handler, session, session_id, id, **kwargs):
    req = request_dao.get_by_id(int(id))
    if not req:
        handler.send_html('<h1>404</h1>', 404)
        return
    if session['role'] == 'tenant' and req['tenant_id'] != session['user_id']:
        handler.send_redirect('/requests')
        return

    body = handler._parse_body()
    work_type = body.get('work_type', '').strip()
    work_volume = body.get('work_volume', '').strip()
    preferred_time = body.get('preferred_time', '').strip()

    if not work_type or not work_volume or not preferred_time:
        html = render('requests/form.html', request=req,
                      error='Заповніть всі поля', session=session)
        handler.send_html(html, 400)
        return

    request_dao.update(int(id), work_type, work_volume, preferred_time)
    logger.info(f"Request {id} updated")
    handler.send_redirect('/requests')


def request_delete_post(handler, session, session_id, id, **kwargs):
    req = request_dao.get_by_id(int(id))
    if not req:
        handler.send_html('<h1>404</h1>', 404)
        return
    if session['role'] == 'tenant' and req['tenant_id'] != session['user_id']:
        handler.send_redirect('/requests')
        return
    request_dao.delete(int(id))
    logger.info(f"Request {id} deleted")
    handler.send_redirect('/requests')