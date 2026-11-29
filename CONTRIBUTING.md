# Contributing

Thanks for helping! Bug reports, ideas and pull requests are all welcome.

## How to help

1. **Fork and clone**

   ```bash
   git clone https://github.com/<your-user>/scripts.git tools
   cd tools
   python3 -m pip install -r odoo-cli/requirements.txt requests python-dotenv
   ```

2. **Make your change.** Keep odoo-cli command handlers in
   `odoo-cli/src/commands/`, and shared configuration, services and terminal
   output in their own folders. Keep the `run.sh` and `test.sh` entry points
   working, along with existing CLI configuration files.

3. **Run the checks** (the same ones CI runs):

   ```bash
   python3 -m compileall -q odoo-cli/src conflict-detector
   for f in odoo-cli/*.sh odoo-version-db/*.sh; do bash -n "$f"; done
   (cd odoo-cli/src && python3 -c "import main, cli, commands, configuration, services, terminal")
   ```

   Then try your change by hand with `bash odoo-cli/run.sh`. The repository
   has no automated test suite; please do not add test files.

4. **Open a pull request** against `master`. Use a commit title like
   `[FIX] odoo-cli: short description` (tags: `[FIX]`, `[IMP]`, `[ADD]`,
   `[REF]`), say what changed and why, and fill in the PR template.

## Reporting bugs

Open an issue with the bug report template. Include your Odoo version, OS,
Python version and the exact steps to reproduce.
