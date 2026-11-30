# SPDX-FileCopyrightText: Copyright © 2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Protect the migrated Snap collection dependencies."""

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_collection_dependencies() -> None:
    """Use the organization namespace for shared dependencies."""
    metadata = yaml.safe_load((ROOT / "galaxy.yml").read_text(encoding="utf-8"))
    assert {"cookscodeinc.pkgs", "cookscodeinc.utils"} <= set(metadata["dependencies"])
    assert not any(name.startswith("jcook3701.") for name in metadata["dependencies"])


@pytest.mark.parametrize("role", ["code", "htop"])
def test_snap_role_dependency(role: str) -> None:
    """Ensure each Snap installer calls the migrated package manager role."""
    path = ROOT / "roles" / role / "tasks/main.yml"
    tasks = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert [
        task["ansible.builtin.include_role"]["name"]
        for task in tasks
        if "ansible.builtin.include_role" in task
    ] == ["cookscodeinc.pkgs.snap"]
