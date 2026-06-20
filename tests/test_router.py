import unittest

from app.core.router import Router


class TestRouter(unittest.TestCase):
    def setUp(self):
        self.router = Router()

    def dummy_handler(self):
        return "OK"

    def test_register_and_resolve_exact_route(self):
        self.router.register("GET", "/home", self.dummy_handler)

        handler, kwargs = self.router.resolve("GET", "/home")

        self.assertIsNotNone(handler)
        self.assertEqual(handler, self.dummy_handler)
        self.assertEqual(kwargs, {})

    def test_route_not_found(self):
        self.router.register("GET", "/home", self.dummy_handler)

        handler, kwargs = self.router.resolve("GET", "/about")

        self.assertIsNone(handler)
        self.assertEqual(kwargs, {})

    def test_method_not_allowed(self):
        self.router.register("POST", "/data", self.dummy_handler)

        handler, kwargs = self.router.resolve("GET", "/data")

        self.assertIsNone(handler)
        self.assertEqual(kwargs, {})

    def test_get_helper_registers_route(self):
        self.router.get("/login", self.dummy_handler)

        handler, kwargs = self.router.resolve("GET", "/login")

        self.assertEqual(handler, self.dummy_handler)
        self.assertEqual(kwargs, {})

    def test_post_helper_registers_route(self):
        self.router.post("/login", self.dummy_handler)

        handler, kwargs = self.router.resolve("POST", "/login")

        self.assertEqual(handler, self.dummy_handler)
        self.assertEqual(kwargs, {})

    def test_dynamic_route_with_parameter(self):
        self.router.register("GET", "/requests/<id>/edit", self.dummy_handler)

        handler, kwargs = self.router.resolve("GET", "/requests/123/edit")

        self.assertEqual(handler, self.dummy_handler)
        self.assertEqual(kwargs, {"id": "123"})

    def test_dynamic_route_wrong_method(self):
        self.router.register("POST", "/requests/<id>/edit", self.dummy_handler)

        handler, kwargs = self.router.resolve("GET", "/requests/123/edit")

        self.assertIsNone(handler)
        self.assertEqual(kwargs, {})
        

if __name__ == "__main__":
    unittest.main()