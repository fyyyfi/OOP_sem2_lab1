import logging
from app.models.team import TeamDAO, WorkPlanDAO
from app.models.request import RequestDAO
from app.core.template import render

logger = logging.getLogger(__name__)

# Екземпляри DAO
request_dao = RequestDAO()
team_dao = TeamDAO()
workplan_dao = WorkPlanDAO()


def workplan_list(handler, session, session_id, **kwargs):
    if session['role'] != 'dispatcher':
        handler.send_redirect('/')
        return
    plans = workplan_dao.get_all()
    html = render('workplan/list.html', plans=plans, session=session)
    handler.send_html(html)


def workplan_new_get(handler, session, session_id, **kwargs):
    if session['role'] != 'dispatcher':
        handler.send_redirect('/')
        return
    teams = team_dao.get_all()
    all_requests = request_dao.get_all()
    available = [r for r in all_requests if r['status'] != 'done']
    html = render('workplan/form.html', teams=teams,
                  requests=available, error=None, session=session)
    handler.send_html(html)


def workplan_new_post(handler, session, session_id, **kwargs):
    if session['role'] != 'dispatcher':
        handler.send_redirect('/')
        return
    body = handler._parse_body()
    team_id = body.get('team_id', '').strip()
    request_id = body.get('request_id', '').strip()
    scheduled_time = body.get('scheduled_time', '').strip()
    notes = body.get('notes', '').strip()

    if not team_id or not request_id or not scheduled_time:
        teams = team_dao.get_all()
        all_requests = request_dao.get_all()
        available = [r for r in all_requests if r['status'] != 'done']
        html = render('workplan/form.html', teams=teams,
                      requests=available,
                      error='Заповніть всі поля', session=session)
        handler.send_html(html, 400)
        return

    workplan_dao.create(int(team_id), int(request_id), scheduled_time, notes)
    request_dao.update_status(int(request_id), 'done')
    logger.info(f"Work plan created for team {team_id}")
    handler.send_redirect('/work-plan')