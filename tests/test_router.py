import unittest
from app.core.router import Router

class TestRouter(unittest.TestCase):
    def setUp(self):
        """Ініціалізація перед кожним тестом"""
        self.router = Router()

    def dummy_handler(self):
        """Допоміжна функція-заглушка для маршрутів"""
        return "OK"

    def test_add_and_get_exact_route(self):
        """Перевірка додавання та пошуку точного маршруту"""
        self.router.add_route('GET', '/home', self.dummy_handler)
        
        handler, kwargs = self.router.get_route('GET', '/home')
        
        self.assertIsNotNone(handler)
        self.assertEqual(handler.__name__, 'dummy_handler')
        self.assertEqual(kwargs, {})

    def test_route_not_found(self):
        """Перевірка пошуку неіснуючого маршруту"""
        self.router.add_route('GET', '/home', self.dummy_handler)
        
        handler, kwargs = self.router.get_route('GET', '/about')
        
        self.assertIsNone(handler)
        self.assertEqual(kwargs, {})

    def test_method_not_allowed(self):
        """Перевірка доступу до існуючого маршруту, але з іншим HTTP-методом"""
        self.router.add_route('POST', '/data', self.dummy_handler)
        
        handler, kwargs = self.router.get_route('GET', '/data')
        
        self.assertIsNone(handler)