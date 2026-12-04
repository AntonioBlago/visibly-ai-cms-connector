"""The version is written in three places and has to agree in all of them."""

import re
from pathlib import Path

import ai_content_autopilot

ROOT = Path(__file__).resolve().parent.parent


def _pyproject_version() -> str:
    text = (ROOT / 'pyproject.toml').read_text(encoding='utf-8')
    return re.search(r'^version = "([^"]+)"$', text, re.MULTILINE).group(1)


def test_package_version_matches_pyproject():
    assert ai_content_autopilot.__version__ == _pyproject_version()


def test_changelog_has_an_entry_for_the_version():
    changelog = (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')
    first_release = re.search(r'^## (\d+\.\d+\.\d+) ', changelog, re.MULTILINE).group(1)
    assert first_release == _pyproject_version()
