import os
from jinja2 import Environment, FileSystemLoader

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEMPLATES_DIR = os.path.join(BASE_DIR, 'views', 'templates')

env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))


def render(template_name: str, **context) -> str:
    template = env.get_template(template_name)
    return template.render(**context)