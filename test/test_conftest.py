"""Tests for the JUnit writer in the root conftest."""

import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

SUBJECT = """def test_passes():
    assert True


def helper():
    raise ValueError("boom")


def test_fails_below_its_def():
    value = 1
    assert value == 2


def test_fails_in_a_helper():
    helper()


@pytest.fixture
def broken():
    raise RuntimeError("no fixture")


def test_fails_in_setup(broken):
    pass


def test_fails_in_another_file():
    outside()
"""


@pytest.fixture(scope="module")
def lines(tmp_path_factory: pytest.TempPathFactory) -> dict:
    """Run the writer over a small project and read the line of each test case."""
    project = tmp_path_factory.mktemp("project")
    shutil.copy(Path(__file__).parent.parent / "conftest.py", project)
    (project / "pytest.ini").write_text("[pytest]\n")
    (project / "test_subject.py").write_text("import pytest\nfrom other import outside\n\n" + SUBJECT)
    (project / "other.py").write_text("def outside():\n    raise ValueError('boom')\n")
    (project / "test_first_line.py").write_text("def test_first_line():\n    assert 1 == 2\n")
    subprocess.run(  # noqa: S603
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", "--xml-junit-dir=out"],
        cwd=project,
        check=False,
        capture_output=True,
    )
    root = ET.parse(project / "out" / "junit.xml").getroot()  # noqa: S314
    return {case.attrib["name"]: case.attrib["line"] for case in root.iter("testcase")}


@pytest.mark.parametrize(
    ("name", "line"),
    [
        ("test_first_line", "2"),
        ("test_passes", "4"),
        ("test_fails_below_its_def", "14"),
        ("test_fails_in_a_helper", "9"),
        ("test_fails_in_setup", "23"),
        ("test_fails_in_another_file", "31"),
    ],
)
def test_line_of_each_case(lines: dict, name: str, line: str) -> None:
    """The line attribute is 1-based and points at the failure in the test file."""
    assert lines[name] == line
