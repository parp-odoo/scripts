"""Apply invocation-only browser options after Odoo's normal server setup."""

import inspect
import runpy
import sys
from contextlib import ExitStack, contextmanager
from functools import wraps
from pathlib import Path


def _override_arguments(method, overrides):
    signature = inspect.signature(method)
    keyword_arguments = next((
        name for name, parameter in signature.parameters.items()
        if parameter.kind == inspect.Parameter.VAR_KEYWORD
    ), None)

    @wraps(method)
    def wrapped(*args, **kwargs):
        bound = signature.bind(*args, **kwargs)
        for name, value in overrides.items():
            if name in signature.parameters:
                bound.arguments[name] = value
            elif keyword_arguments:
                bound.arguments.setdefault(keyword_arguments, {})[name] = value
            else:
                raise TypeError(f"{method.__qualname__} does not support {name}")
        return method(*bound.args, **bound.kwargs)

    return wrapped


@contextmanager
def browser_overrides(http_case, *, watch=None, browser_debug=None, step_delay=None):
    """Override both tour JS options and browser arguments, including positional calls."""
    browser_options = {
        name: value for name, value in (("watch", watch), ("debug", browser_debug))
        if value is not None
    }
    tour_options = dict(browser_options)
    if step_delay is not None:
        tour_options["step_delay"] = step_delay
    originals = {}
    try:
        for name, overrides in (("browser_js", browser_options), ("start_tour", tour_options)):
            if overrides:
                originals[name] = getattr(http_case, name)
                setattr(http_case, name, _override_arguments(originals[name], overrides))
        yield
    finally:
        for name, method in originals.items():
            setattr(http_case, name, method)


def run_odoo(binary, arguments, *, watch=None, browser_debug=None, step_delay=None):
    """Run the selected checkout, installing overrides only once Odoo is configured."""
    binary = Path(binary).resolve()
    original_argv = sys.argv
    original_path = sys.path[:]
    sys.argv = [str(binary), *arguments]
    sys.path.insert(0, str(binary.parent))
    try:
        # Import the chosen Odoo checkout, with the same import path as odoo-bin.
        import odoo.cli
        from odoo.service import server

        original_load = server.load_server_wide_modules
        with ExitStack() as stack:
            applied = False

            @wraps(original_load)
            def load_with_browser_options():
                nonlocal applied
                result = original_load()
                if not applied:
                    from odoo.tests.common import HttpCase

                    stack.enter_context(browser_overrides(
                        HttpCase, watch=watch, browser_debug=browser_debug, step_delay=step_delay,
                    ))
                    applied = True
                return result

            server.load_server_wide_modules = load_with_browser_options
            try:
                runpy.run_path(str(binary), run_name="__main__")
            finally:
                server.load_server_wide_modules = original_load
    finally:
        sys.argv = original_argv
        sys.path[:] = original_path
