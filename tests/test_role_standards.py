# SPDX-FileCopyrightText: Copyright (c) 2025-2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Every role follows the current role standard, so new roles are built right and old ones are caught up.

The standard (the openldap and kerberos roles of cookscodeinc.pkgs are the reference):

- tasks/state/install.yml, uninstall.yml and teardown.yml, chosen by <role>_state;
- OS-specific values only in vars/<os_family>.yml (debian, redhat, archlinux), named <role>_os_*, loaded by
  tasks/main.yml from ansible_facts['os_family'] and joined in vars/main.yml;
- defaults/main.yml names start with <role>_, include <role>_state, and are the options of
  meta/argument_specs.yml (any default given there equals the one in defaults/main.yml);
- a README.md.

Roles made before the standard are listed in NOT_YET_STANDARD. The list may only shrink: a role leaves it once it
passes, and no name is ever added. Roles are brought up to the standard, never removed to empty the list.
"""

from pathlib import Path
from typing import Any

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
OS_FAMILIES = ("debian", "redhat", "archlinux")
STATES = ("install", "uninstall", "teardown")

# Roles made before the standard, with gaps still to close. Only remove names; never add one.
NOT_YET_STANDARD: frozenset[str] = frozenset()


def load(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8")) if path.is_file() else None


def roles(root: Path) -> list[Path]:
    return sorted(
        role
        for role in (root / "roles").glob("*")
        if role.is_dir() and (role / "tasks").is_dir()
    )


def problems(role: Path) -> list[str]:
    """Return every way the role departs from the standard (empty when it meets it)."""
    name = role.name
    found: list[str] = []
    if not (role / "README.md").is_file():
        found.append("README.md is missing")
    for state in STATES:
        if not (role / "tasks/state" / f"{state}.yml").is_file():
            found.append(f"tasks/state/{state}.yml is missing")

    defaults = load(role / "defaults/main.yml") or {}
    if f"{name}_state" not in defaults:
        found.append(f"defaults/main.yml has no {name}_state")
    foreign = sorted(key for key in defaults if not key.startswith(f"{name}_"))
    if foreign:
        found.append(f"defaults not named {name}_*: {', '.join(foreign)}")
    specs = load(role / "meta/argument_specs.yml") or {}
    options = (specs.get("argument_specs", {}).get("main", {}) or {}).get(
        "options"
    ) or {}
    if set(defaults) != set(options):
        missing = sorted(set(defaults) - set(options))
        extra = sorted(set(options) - set(defaults))
        found.append(
            "defaults and meta/argument_specs.yml differ"
            f" (not in the specification: {missing}; not in defaults: {extra})"
        )
    for key in sorted(set(defaults) & set(options)):
        # A specification may leave a default out (long example lists); one it does give must match.
        if "default" in options[key] and options[key]["default"] != defaults[key]:
            found.append(
                f"{key}: the argument_specs default differs from defaults/main.yml"
            )

    os_files = {family: role / "vars" / f"{family}.yml" for family in OS_FAMILIES}
    present = {family: path for family, path in os_files.items() if path.is_file()}
    if present:
        for family in OS_FAMILIES:
            if family not in present:
                found.append(f"vars/{family}.yml is missing")
        for family, path in present.items():
            wrong = sorted(
                key for key in load(path) or {} if not key.startswith(f"{name}_os_")
            )
            if wrong:
                found.append(
                    f"vars/{family}.yml names not {name}_os_*: {', '.join(wrong)}"
                )
        main_vars = role / "vars/main.yml"
        if not main_vars.is_file() or f"{name}_os_" not in main_vars.read_text(
            encoding="utf-8"
        ):
            found.append(f"vars/main.yml does not join the {name}_os_* values")
        main_tasks = role / "tasks/main.yml"
        if not main_tasks.is_file() or "os_family" not in main_tasks.read_text(
            encoding="utf-8"
        ):
            found.append("tasks/main.yml does not load vars/<os_family>.yml")
    return found


@pytest.mark.parametrize(
    "role",
    [role for role in roles(ROOT) if role.name not in NOT_YET_STANDARD],
    ids=lambda r: r.name,
)
def test_role_meets_the_standard(role: Path) -> None:
    assert problems(role) == []


def test_not_yet_standard_lists_only_roles_that_still_have_gaps() -> None:
    """A role that now passes must leave the list, so the list shows exactly what is left to do."""
    names = {role.name: role for role in roles(ROOT)}
    for name in sorted(NOT_YET_STANDARD):
        assert name in names, f"{name} is listed but is not a role here"
        assert problems(
            names[name]
        ), f"{name} meets the standard now: remove it from NOT_YET_STANDARD"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def standard_role(root: Path) -> Path:
    role = root / "roles/example"
    write(role / "README.md", "# example\n")
    for state in STATES:
        write(role / "tasks/state" / f"{state}.yml", "---\n[]\n")
    write(
        role / "tasks/main.yml",
        "---\n- name: Load the OS values\n"
        '  ansible.builtin.include_vars: "vars/os.yml"\n'
        "  when: ansible_facts['os_family'] is defined\n",
    )
    write(role / "defaults/main.yml", "---\nexample_state: present\nexample_port: 80\n")
    write(
        role / "meta/argument_specs.yml",
        "---\nargument_specs:\n  main:\n    options:\n"
        "      example_state:\n        type: str\n        default: present\n"
        "      example_port:\n        type: int\n        default: 80\n",
    )
    for family in OS_FAMILIES:
        write(role / "vars" / f"{family}.yml", "---\nexample_os_pkg_names: [example]\n")
    write(role / "vars/main.yml", '---\nexample_pkg_names: "example_os_pkg_names"\n')
    return role


def test_checker_accepts_a_standard_role(tmp_path: Path) -> None:
    assert problems(standard_role(tmp_path)) == []


def test_checker_reports_each_gap(tmp_path: Path) -> None:
    role = standard_role(tmp_path)
    (role / "README.md").unlink()
    (role / "tasks/state/teardown.yml").unlink()
    (role / "vars/archlinux.yml").unlink()
    write(role / "vars/debian.yml", "---\npkg_names: [example]\n")
    write(role / "defaults/main.yml", "---\nexample_port: 81\nport: 1\n")
    found = problems(role)
    assert "README.md is missing" in found
    assert "tasks/state/teardown.yml is missing" in found
    assert "vars/archlinux.yml is missing" in found
    assert "vars/debian.yml names not example_os_*: pkg_names" in found
    assert "defaults/main.yml has no example_state" in found
    assert "defaults not named example_*: port" in found
    assert (
        "example_port: the argument_specs default differs from defaults/main.yml"
        in found
    )
    assert any(
        line.startswith("defaults and meta/argument_specs.yml differ") for line in found
    )
