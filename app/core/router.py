import logging
import re

logger = logging.getLogger(__name__)


class Router:
    def __init__(self):
        self.routes = {}

    def register(self, method, path, handler_func):
        key = (method.upper(), path)
        self.routes[key] = handler_func
        logger.debug(f"Registered route: {method.upper()} {path}")

    def get(self, path, handler_func):
        self.register('GET', path, handler_func)

    def post(self, path, handler_func):
        self.register('POST', path, handler_func)

    def resolve(self, method, path):
        # Спочатку шукаємо точний збіг
        key = (method.upper(), path)
        if key in self.routes:
            return self.routes[key], {}

        # Потім шукаємо маршрути з параметрами /requests/123
        for (route_method, route_path), handler_func in self.routes.items():
            if route_method != method.upper():
                continue
            pattern = re.sub(r'<(\w+)>', r'(?P<\1>[^/]+)', route_path)
            match = re.fullmatch(pattern, path)
            if match:
                return handler_func, match.groupdict()

        logger.warning(f"No route found: {method} {path}")
        return None, {}


router = Router()