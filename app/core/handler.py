import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from http.server import BaseHTTPRequestHandler
from http.cookies import SimpleCookie
import urllib.parse
import logging
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from app.core.session import get_session, get_session_id_from_cookie

logger = logging.getLogger(__name__)

class AppHandler(BaseHTTPRequestHandler):

    def log_message(self, format, *args):
        logger.info(f"{self.address_string()} - {format % args}")

    def _get_session(self):
        cookie_header = self.headers.get('Cookie', '')
        session_id = get_session_id_from_cookie(cookie_header)
        if session_id:
            return get_session(session_id), session_id
        return None, None

    def _parse_body(self):
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length == 0:
            return {}
        raw = self.rfile.read(content_length).decode('utf-8')
        return dict(urllib.parse.parse_qsl(raw))

    def _parse_query(self):
        parsed = urllib.parse.urlparse(self.path)
        return dict(urllib.parse.parse_qsl(parsed.query))

    def _get_path(self):
        return urllib.parse.urlparse(self.path).path

    def send_html(self, html: str, status: int = 200):
        encoded = html.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(encoded)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(encoded)

    def send_redirect(self, location: str):
        self.send_response(302)
        self.send_header('Location', location)
        self.end_headers()

    def send_redirect_with_cookie(self, location: str, session_id: str):
        self.send_response(302)
        self.send_header('Location', location)
        self.send_header('Set-Cookie', f'session_id={session_id}; HttpOnly; Path=/')
        self.end_headers()

    def send_delete_cookie(self, location: str):
        self.send_response(302)
        self.send_header('Location', location)
        self.send_header('Set-Cookie', 'session_id=; HttpOnly; Path=/; Max-Age=0')
        self.end_headers()

    def _handle(self, method):
        from app.core.router import router
        path = self._get_path()
        session, session_id = self._get_session()

        # ОСЬ ТУТ ДОДАНО ДОЗВІЛ НА РЕЄСТРАЦІЮ
        public_paths = ['/login', '/logout', '/register']
        if path not in public_paths and session is None:
            self.send_redirect('/login')
            return

        handler_func, params = router.resolve(method, path)

        if handler_func is None:
            self.send_html('<h1>404 — Сторінку не знайдено</h1>', 404)
            return

        try:
            handler_func(self, session=session, session_id=session_id, **params)
        except Exception as e:
            logger.error(f"Handler error: {e}", exc_info=True)
            self.send_html('<h1>500 — Внутрішня помилка сервера</h1>', 500)

    def do_GET(self):
        self._handle('GET')

    def do_POST(self):
        self._handle('POST')