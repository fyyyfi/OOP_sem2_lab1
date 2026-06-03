import logging
from app.models.team import TeamDAO, WorkPlanDAO
from app.models.specialist import SpecialistDAO
from app.models.request import RequestDAO
from app.core.template import render

logger = logging.getLogger(__name__)

# Екземпляри DAO
request_dao = RequestDAO()
specialist_dao = SpecialistDAO()
team_dao = TeamDAO()


def teams_list(handler, session, session_id, **kwargs):
    if session['role'] != 'dispatcher':
        handler.send_redirect('/')
        return
    teams = team_dao.get_all()
    html = render('teams/list.html', teams=teams, session=session)
    handler.send_html(html)


def team_new_get(handler, session, session_id, **kwargs):
    if session['role'] != 'dispatcher':
        handler.send_redirect('/')
        return
    specialists = specialist_dao.get_available()
    requests = request_dao.get_all()
    pending = [r for r in requests if r['status'] == 'pending']
    html = render('teams/form.html', specialists=specialists,
                  requests=pending, error=None, session=session)
    handler.send_html(html)


def team_new_post(handler, session, session_id, **kwargs):
    if session['role'] != 'dispatcher':
        handler.send_redirect('/')
        return
    body = handler._parse_body()
    name = body.get('name', '').strip()
    request_id = body.get('request_id', '').strip()
    specialist_ids = body.get('specialist_ids', '').strip()

    if not name or not request_id or not specialist_ids:
        specialists = specialist_dao.get_available()
        requests = request_dao.get_all()
        pending = [r for r in requests if r['status'] == 'pending']
        html = render('teams/form.html', specialists=specialists,
                      requests=pending,
                      error='Заповніть всі поля', session=session)
        handler.send_html(html, 400)
        return

    team_id = team_dao.create(name, int(request_id))
    for sid in specialist_ids.split(','):
        sid = sid.strip()
        if sid.isdigit():
            team_dao.add_specialist(team_id, int(sid))
    request_dao.update_status(int(request_id), 'assigned')
    logger.info(f"Team {team_id} created for request {request_id}")
    handler.send_redirect('/teams')


def team_delete_post(handler, session, session_id, id, **kwargs):
    if session['role'] != 'dispatcher':
        handler.send_redirect('/')
        return
    team_dao.delete(int(id))
    logger.info(f"Team {id} deleted")
    handler.send_redirect('/teams')