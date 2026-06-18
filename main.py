import logging
import sys
from http.server import HTTPServer

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('app.log', encoding='utf-8')
    ]
)

logger = logging.getLogger(__name__)

def register_routes():
    from app.core.router import router
    from app.controllers.auth_controller import (
        login_get, login_post, logout_get, register_get, register_post
    )
    from app.controllers.request_controller import (
        requests_list, request_new_get, request_new_post,
        request_edit_get, request_edit_post, request_delete_post
    )
    from app.controllers.team_controller import (
        teams_list, team_new_get, team_new_post, team_delete_post
    )
    from app.controllers.workplan_controller import (
        workplan_list, workplan_new_get, workplan_new_post
    )

    # Auth
    router.get('/login', login_get)
    router.post('/login', login_post)
    router.get('/register', register_get)
    router.post('/register', register_post)
    router.get('/logout', logout_get)

    # Головна сторінка — редірект на заявки
    router.get('/', lambda h, **kw: h.send_redirect('/requests'))

    # Заявки
    router.get('/requests', requests_list)
    router.get('/requests/new', request_new_get)
    router.post('/requests/new', request_new_post)
    router.get('/requests/<id>/edit', request_edit_get)
    router.post('/requests/<id>/edit', request_edit_post)
    router.post('/requests/<id>/delete', request_delete_post)

    # Бригади
    router.get('/teams', teams_list)
    router.get('/teams/new', team_new_get)
    router.post('/teams/new', team_new_post)
    router.post('/teams/<id>/delete', team_delete_post)

    # План робіт
    router.get('/work-plan', workplan_list)
    router.get('/work-plan/new', workplan_new_get)
    router.post('/work-plan/new', workplan_new_post)

    logger.info("All routes registered")

def update_user_passwords():
    import hashlib
    from app.db.connection import get_cursor
    from app.models.user import UserDAO

    def hash_password(p):
        return hashlib.sha256(p.encode()).hexdigest()

    user_dao = UserDAO()
    users = user_dao.get_all()
    cursor = get_cursor()
    for user in users:
        if len(user.get_password()) != 64:
            hashed = hash_password(user.get_password())
            cursor.execute(
                "UPDATE users SET password = %s WHERE id = %s",
                (hashed, user.id)
            )
    logger.info("Passwords checked and updated")

def main():
    import config
    from app.core.handler import AppHandler

    register_routes()
    update_user_passwords()

    server_address = (config.SERVER_HOST, config.SERVER_PORT)
    httpd = HTTPServer(server_address, AppHandler)

    logger.info(f"Server started at http://{config.SERVER_HOST}:{config.SERVER_PORT}")
    logger.info("Press Ctrl+C to stop")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        logger.info("Server stopped")
        from app.db.connection import Database
        Database.close()

if __name__ == '__main__':
    main()