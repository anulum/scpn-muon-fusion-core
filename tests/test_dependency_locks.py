# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# SCPN Muon Fusion Core — dependency lock integrity tests

"""Hash-locked install sets stay complete and agree with their inputs."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
LOCKS = sorted(REPO.glob("requirements-*.txt"))
PYPROJECT = tomllib.loads((REPO / "pyproject.toml").read_text(encoding="utf-8"))
GROUPS: dict[str, list[str]] = PYPROJECT["dependency-groups"]
WORKFLOWS = sorted((REPO / ".github" / "workflows").glob("*.yml"))
PIN = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)==(\S+)$")
ACCEPTED_INSTALL = re.compile(r"pip install --require-hashes -r \S+(?: -r \S+)*$")


def _normalise(name: str) -> str:
    """Return the PEP 503 normalised form of a distribution name.

    Parameters
    ----------
    name
        Distribution name as written in a requirement.

    Returns
    -------
    str
        Lower-case name with runs of ``-``, ``_`` and ``.`` collapsed to ``-``.
    """
    return re.sub(r"[-_.]+", "-", name).lower()


def _entries(lock: Path) -> list[str]:
    """Split a lock file into its requirement entries.

    Parameters
    ----------
    lock
        Hash-locked requirement file.

    Returns
    -------
    list of str
        One string per requirement, continuation lines included.
    """
    entries: list[str] = []
    for line in lock.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith(" "):
            entries[-1] += "\n" + line
        else:
            entries.append(line)
    return entries


def _pins(lock: Path) -> dict[str, str]:
    """Return the exact pins of one lock.

    Parameters
    ----------
    lock
        Hash-locked requirement file.

    Returns
    -------
    dict[str, str]
        Version of each distribution under its normalised name.
    """
    return {
        _normalise(match.group(1)): match.group(2)
        for entry in _entries(lock)
        if (match := PIN.match(entry.split(" \\", 1)[0]))
    }


def test_every_dependency_group_has_its_lock() -> None:
    """Each group of pyproject.toml is compiled into the lock of its name."""
    names = {lock.name for lock in LOCKS}
    assert set(GROUPS) == {"dev", "audit"}
    assert {f"requirements-{group}.txt" for group in GROUPS} == names


@pytest.mark.parametrize("lock", LOCKS, ids=lambda path: path.name)
def test_every_locked_requirement_carries_a_digest(lock: Path) -> None:
    """Every entry is an exact pin or archive with at least one sha256 digest."""
    entries = _entries(lock)
    assert entries, lock.name
    for entry in entries:
        head = entry.split(" \\", 1)[0]
        assert "==" in head or " @ https://" in head, head
        assert "--hash=sha256:" in entry, head


@pytest.mark.parametrize("lock", LOCKS, ids=lambda path: path.name)
def test_every_lock_is_regenerated_by_make(lock: Path) -> None:
    """``make lock`` writes every committed lock file."""
    makefile = (REPO / "Makefile").read_text(encoding="utf-8")
    assert f"> {lock.name}" in makefile, lock.name


@pytest.mark.parametrize("group", GROUPS)
def test_group_pins_are_exact_and_locked_unchanged(group: str) -> None:
    """Each tool of a group is pinned exactly and locked at the same version."""
    locked = _pins(REPO / f"requirements-{group}.txt")
    for requirement in GROUPS[group]:
        match = PIN.match(requirement)
        assert match, requirement
        assert locked.get(_normalise(match.group(1))) == match.group(2), requirement


@pytest.mark.parametrize("workflow", WORKFLOWS, ids=lambda path: path.name)
def test_workflows_install_only_from_locks(workflow: Path) -> None:
    """Every CI install takes its distributions from a hash-locked file."""
    for line in workflow.read_text(encoding="utf-8").splitlines():
        command = line.strip().removeprefix("run: ")
        if "pip install" in command:
            assert ACCEPTED_INSTALL.search(command), command
