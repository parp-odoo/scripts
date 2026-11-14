"""Shared repository inspection and Git operations, without prompts or config I/O."""

import runpy
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from git import Repo
from git.exc import GitError


class RepositoryError(RuntimeError):
    """A repository could not be inspected or switched."""


class RepositoryManager:
    def __init__(self, repo_factory=Repo):
        self.repo_factory = repo_factory

    def current_version(self, path):
        try:
            if not path:
                raise ValueError("Configure the Community repository first.")
            # Load release.py directly so importing Odoo and its dependencies is unnecessary.
            release = runpy.run_path(str(Path(path) / "odoo" / "release.py"))
            major, minor, _, level, *_ = release["version_info"]
            if str(major).startswith("saas~"):
                return f"{major}.{minor}".replace("saas~", "saas-", 1)
            if level != "final":
                return "master"
            return f"{major}.{minor}"
        except (OSError, SyntaxError, KeyError, TypeError, ValueError, NameError) as error:
            raise RepositoryError(f"Cannot determine the version in {path}: {error}") from error

    def switch(self, path, version):
        try:
            repo = self.repo_factory(path)
            for remote in repo.remotes:
                remote.fetch()
            repo.git.checkout(version)
            repo.git.pull("--rebase")
        except (GitError, OSError) as error:
            raise RepositoryError(f"Cannot update repository at {path}: {error}") from error

    def switch_all(self, paths, version):
        paths = list(dict.fromkeys(path for path in paths if path))
        if not paths:
            return
        with ThreadPoolExecutor(max_workers=len(paths)) as executor:
            # Consume every result so failures reach the caller before saving a version.
            list(executor.map(lambda path: self.switch(path, version), paths))

    def switch_extra_demo(self, path, version):
        if not path:
            return
        try:
            repo = self.repo_factory(path)
            if repo.git.rev_parse("--abbrev-ref", "HEAD") != version:
                repo.git.checkout(version)
        except (GitError, OSError) as error:
            raise RepositoryError(f"Cannot switch extra demo at {path}: {error}") from error
