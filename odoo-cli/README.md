# Odoo CLI

Configure your Odoo workspace, start the server, switch versions, and run selected
Odoo tests from the terminal.

## Watch the demo

https://github.com/user-attachments/assets/5b66baff-0572-415b-9bf5-58a591507cad

[Watch the 30-second demo with audio](docs/odoo-cli-demo.mp4).
It covers aliases, configuration, starting the server, VS Code debugging, and
running a selected test. Live terminal footage is sped up, with short instruction
cards for aliases and VS Code.

## Get started

Activate the Python environment you normally use for Odoo. From the root of this
repository, install the CLI requirements:

```bash
python3 -m pip install -r odoo-cli/requirements.txt
```

Then open the menu:

```bash
bash odoo-cli/run.sh
```

Use the arrow keys to choose an option and press **Enter**. Press **Q** or
**Esc** to leave the menu.

## Add shortcuts

Use aliases to open the CLI and run tests from any directory:

```bash
alias odoo='bash /full/path/to/tools/odoo-cli/run.sh'
alias odoo-test='bash /full/path/to/tools/odoo-cli/test.sh'
```

Replace `/full/path/to/tools` with this repository's location. To keep the
shortcuts, add those lines to `~/.bashrc` for Bash or `~/.zshrc` for Zsh, then open
a new terminal.

Now use `odoo` to open the menu, or `odoo-test ':TestClass'` to run selected tests.

## Configure your workspace

Choose **Initialize configuration** and enter:

- The path to your Odoo Enterprise folder.
- The path to your Odoo Community folder.
- The port to use, such as `8069`.
- A separate port for tests, such as `8021`.
- The path to your `odoo.conf` file.

The CLI remembers these details. Choose the same option whenever you need to
change them.

## Start the server

Open the menu and choose **Run Odoo server**:

```bash
bash odoo-cli/run.sh
```

Once startup finishes, open [localhost:8069](http://localhost:8069) in your browser.
If you chose another port, use that port instead. Keep the terminal open while
using Odoo, and press **Ctrl+C** when you want to stop the server.

The CLI detects the version from the Community folder's `odoo/release.py`, even
on custom branches or a detached HEAD. Development releases use `master`, stable
releases use names such as `19.0`, and SaaS releases use names such as `saas-18.4`.
If the release metadata cannot be read, the CLI prompts for the version.

## Run selected tests

Use an existing Odoo database with the modules you want to test already installed.
Pass a test name, class, or module to the test launcher:

```bash
bash odoo-cli/test.sh '.test_some_code'
bash odoo-cli/test.sh ':TestClass'
bash odoo-cli/test.sh '/point_of_sale'
```

Tests use their own port, **8021** by default, so you can keep the server running
in one terminal and run tests in another. Choose a different test port in
**Initialize configuration** if needed. Existing configurations use `8021`
automatically. Both commands use the current version's database.

The video uses `:TestIrHttpConverters`, an existing Odoo test class.

The CLI remembers the last selector. To run it again:

```bash
bash odoo-cli/test.sh
```

On your first run, omitting the selector prompts you to enter one. Passing a new
selector replaces the saved choice. Tests stop automatically when they finish;
check the terminal for the results.

For a selector beginning with a minus sign, add `--` before it:

```bash
bash odoo-cli/test.sh -- '-slow,/point_of_sale'
```

### Watch and debug browser tests

Pass browser options through the test alias:

```bash
odoo-test ':TestClass' --watch --step-delay 500
odoo-test ':TestClass' --debug --step-delay 1000
```

- `--watch` opens a visible browser so you can watch the test.
- `--debug` opens Chrome DevTools and pauses at the start of a tour. Resume
  in DevTools to continue. This is separate from the VS Code Python debugger.
- `--step-delay 500` waits 500 milliseconds between tour steps.

Watch and browser debugging default to `False`; add `--watch` or `--debug` to
enable them for the current run. Browser debugging also opens a visible browser.
These options are not saved. Omit the selector to reuse the saved one, for example
`odoo-test --watch`. Use `--step-delay 0` for no delay between tour steps.
Options also work with `bash odoo-cli/test.sh`; place them before `--` when your
selector starts with a minus sign. Watching requires a local graphical desktop.
No addon installation or changes to your test code are needed.

## Debug with VS Code

1. Install the **Python Debugger** extension in VS Code.
2. Add the configuration from [`vscode/launch.json`](../vscode/launch.json) to
   `.vscode/launch.json` in your Odoo workspace. If that file already exists, add
   the supplied entry to its list of configurations.
3. Set a breakpoint in your Python code, then start the server with `odoo` and
   choose **Run Odoo server**.
4. Open **Run and Debug**, choose **Odoo: Attach to odoo-cli**, and press **F5**.
   Use Odoo to trigger the code with your breakpoint.

Debugging is enabled automatically. After changing Python code, stop the server
with **Ctrl+C**, start it again, and reattach. To debug tests, choose
**Odoo: Attach to tests** while the tests are running. The server uses debugger
port `5678`; tests use `5679`, allowing both to run at the same time.

## Other menu options

- **Change version** — select an Odoo version, update your repositories, and
  choose whether to start the server afterward.
- **Drop database & run server** — delete the current version's database and
  start again. If the database does not exist, the server starts and creates it.
  This permanently removes any existing data in that database. Starting the server
  after changing versions also drops the selected version's database.
