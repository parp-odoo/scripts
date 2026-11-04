"""Internal entry point for per-run browser test overrides."""

import json
import sys

from services.browser_options import run_odoo


if __name__ == "__main__":
    options, binary, *arguments = sys.argv[1:]
    run_odoo(binary, arguments, **json.loads(options))
