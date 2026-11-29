# 🛠️ Odoo developer tools

Start Odoo, switch versions and run only the tests you need, all from one terminal menu.

[![CI](https://github.com/parp-odoo/scripts/actions/workflows/ci.yml/badge.svg)](https://github.com/parp-odoo/scripts/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/parp-odoo/scripts)](https://github.com/parp-odoo/scripts/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

<p align="center"><img src="docs/demo.gif" alt="odoo-cli demo: aliases, configuration, starting the server, VS Code debugging and running a selected test" width="800"></p>

▶️ [Watch the 30-second demo with audio](odoo-cli/docs/odoo-cli-demo.mp4)

## Install

```bash
git clone https://github.com/parp-odoo/scripts.git tools && python3 -m pip install -r tools/odoo-cli/requirements.txt && bash tools/odoo-cli/run.sh
```

Run it inside the Python environment you use for Odoo. See the
[odoo-cli guide](odoo-cli/README.md) for aliases and configuration.

## ⚙️ odoo-cli
A command-line tool to easily manage Odoo servers, configurations, and operations — making Odoo development faster and more efficient.

👉 For setup instructions, refer to the [odoo-cli](odoo-cli/README.md) guide.

## 🔀 conflict-detector
A script to help detect and analyze Git merge conflicts across branches or commits.  
Use it to quickly spot conflicting areas and improve merge workflows.

## 💻 vscode

Project support files and configuration for Visual Studio Code.  
Includes recommended settings, workspace configurations, and helpful .vscode templates to boost productivity when working on Odoo development.

👉 See the [vscode](./vscode) directory for defaults and guidance.

## 🤝 Contributing

Bug reports, ideas and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
