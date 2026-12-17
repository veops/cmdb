# -*- coding:utf-8 -*-

from jinja2.sandbox import ImmutableSandboxedEnvironment

_ENV = ImmutableSandboxedEnvironment(autoescape=False)

def render_template(source, context):
    return _ENV.from_string(source).render(context or {})
