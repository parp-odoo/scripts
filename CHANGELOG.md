# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-11-29

First public release.

### Added

- **odoo-cli**: a terminal menu to configure the workspace, start the Odoo
  server, switch versions across Community and Enterprise, and drop and
  recreate a version's database.
- **odoo-cli**: `odoo-test` launcher (`test.sh`) to run selected tests by tag,
  remembering the last selector, with browser test options.
- **odoo-cli**: VS Code debugging (debugpy attach) and VS Code tasks.
- **odoo-cli**: aliases to rerun the previous command and toggle the
  `with_extra` / extra demo data flags, plus `--with-test-data` usage.
- **conflict-detector**: detects merge conflicts in your open pull requests,
  including the upgrade repository.
- **odoo-version-db**: script to build ready-to-restore databases for several
  Odoo versions.
- Demo GIF and video, MIT license, contributing guide, issue and pull request
  templates, and a CI workflow that checks Python compilation, shell syntax
  and odoo-cli imports.

### Changed

- **odoo-cli**: commands split into `commands/`, `configuration/`,
  `services/` and `terminal/`, with refreshed documentation.
- **odoo-cli**: improved terminal menu selectors and colors.
- **odoo-cli**: fetch remotes first, and switch repositories in parallel when
  changing versions.
- **odoo-cli**: detect the Odoo version from the Community release metadata.

### Fixed

- **odoo-cli**: allow missing databases and parallel test runs.
- **conflict-detector**: avoid hitting the GitHub API rate limit.

[1.0.0]: https://github.com/parp-odoo/scripts/releases/tag/v1.0.0
